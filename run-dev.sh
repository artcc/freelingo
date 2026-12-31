#!/bin/bash
set -euo pipefail

cd "$(dirname "$0")"
compose=(docker compose -f docker-compose.dev.yml --env-file .env.dev)

# Only Keychain may supply these credentials. Keep unused provider keys empty.
export POSTGRES_PASSWORD= REDIS_PASSWORD= SECRET_KEY=
export ANTHROPIC_API_KEY= DEEPSEEK_API_KEY= GEMINI_API_KEY= OPENAI_API_KEY=

# Resolve providers before accessing Keychain. These values apply only to `config`, never `up`.
if ! config=$(POSTGRES_PASSWORD=unused REDIS_PASSWORD=unused SECRET_KEY=unused \
  "${compose[@]}" config --format json); then
  echo "Cannot resolve docker-compose.dev.yml with .env.dev." >&2
  exit 1
fi

provider() {
  local name=$1 value allowed
  shift
  if ! value=$(printf '%s' "$config" |
    plutil -extract "services.backend.environment.$name" raw -expect string -); then
    echo "Cannot read $name from the backend Compose configuration." >&2
    exit 1
  fi
  for allowed in "$@"; do
    if [[ "$value" == "$allowed" ]]; then
      printf '%s' "$value"
      return
    fi
  done
  echo "Invalid $name. Expected one of: $*. Check .env.dev and shell overrides." >&2
  exit 1
}

LLM_PROVIDER=$(provider LLM_PROVIDER ollama openai anthropic deepseek)
TTS_PROVIDER=$(provider TTS_PROVIDER local openai gemini)
STT_PROVIDER=$(provider STT_PROVIDER local openai)
export LLM_PROVIDER TTS_PROVIDER STT_PROVIDER
unset config

missing=false
load_key() {
  local account=$1 variable=$2 value
  if ! value=$(security find-generic-password -a "$account" -s freelingo -w 2>/dev/null) ||
     [[ -z "${value//[[:space:]]/}" ]]; then
    echo "Missing, empty or inaccessible Keychain entry for $variable:" >&2
    echo "  security add-generic-password -U -a $account -s freelingo -w" >&2
    missing=true
    return
  fi
  export "$variable=$value"
}

load_key postgres POSTGRES_PASSWORD
load_key redis REDIS_PASSWORD
load_key secretkey SECRET_KEY
case "$LLM_PROVIDER" in
  anthropic) load_key anthropic ANTHROPIC_API_KEY ;;
  deepseek) load_key deepseek DEEPSEEK_API_KEY ;;
esac
if [[ "$TTS_PROVIDER" == gemini ]]; then
  load_key gemini GEMINI_API_KEY
fi
if [[ "$LLM_PROVIDER" == openai || "$TTS_PROVIDER" == openai || "$STT_PROVIDER" == openai ]]; then
  load_key openai OPENAI_API_KEY
fi

if [[ "$missing" == true ]]; then
  exit 1
fi

# Rebuild images and refresh anonymous dependency volumes from the new images.
# Persistent application data uses bind mounts under DATA_PATH.
exec "${compose[@]}" up --build --force-recreate --renew-anon-volumes
