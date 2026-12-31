# Development

## Run the application on macOS

### 1. Install the requirements

- Git and a local checkout of this repository.
- [OrbStack](https://orbstack.dev/), or [Colima](https://github.com/abiosoft/colima) with Docker CLI and Compose.
- API credentials for the providers you select.

Start OrbStack before continuing. Python and Node run inside the application containers.
Run the commands below from the repository root.

### 2. Configure the development environment

Edit `.env.dev`:

- Set `DATA_PATH` to a writable directory for database, Redis, avatar, and audio data.
- Keep `POSTGRES_DB`, `POSTGRES_USER` and `AVAILABLE_TARGET_LANGUAGES` set. Compose requires
  nonempty values, including when you run `down`. Use a JSON array for the language codes.
- Leave the `POSTGRES_PASSWORD`, `REDIS_PASSWORD` and `SECRET_KEY` placeholders in `.env.dev`
  so the standalone `down` command can resolve the file. `run-dev.sh` replaces them at startup.
- Select the LLM, TTS, and STT providers and their models.
- Use `http://localhost:3000` for application and billing return URLs.

The development stack contains PostgreSQL, Redis, the backend, and the frontend. Use cloud TTS/STT
unless you have configured separate Kokoro or Whisper services. See
[`Speech services`](specs/speech-services.instructions.md) for provider settings.

### 3. Store credentials

Create the three required entries in macOS Keychain from the terminal:

```bash
security add-generic-password -U -a postgres  -s freelingo -w
security add-generic-password -U -a redis     -s freelingo -w
security add-generic-password -U -a secretkey -s freelingo -w
```

These supply `POSTGRES_PASSWORD`, `REDIS_PASSWORD`, and `SECRET_KEY` (the JWT signing secret).
Add only the entries needed for your selected providers. Anthropic and DeepSeek are LLM options,
Gemini is a TTS option, and one OpenAI key covers any combination of LLM, TTS and STT.

```bash
security add-generic-password -U -a anthropic -s freelingo -w
security add-generic-password -U -a deepseek  -s freelingo -w
security add-generic-password -U -a gemini    -s freelingo -w
security add-generic-password -U -a openai    -s freelingo -w
```

Each command prompts for the secret. `-U` updates an existing entry, and placing `-w` last keeps
the secret out of shell history. Keep these secrets out of `.env.dev`.

`run-dev.sh` uses Compose to resolve provider settings from `.env.dev` with shell overrides and
Compose defaults. The initial `compose config` uses temporary values for the three required secrets.
Before `up`, the script reads each required Keychain entry once and leaves unused provider keys empty.
Ollama and local speech require no provider keys. If any required entry is missing, empty or
inaccessible, the script lists the commands to set it and stops before starting containers.

### 4. Start the application

```bash
./run-dev.sh
```

The script builds the images and runs Docker Compose in the foreground. Logs from all services
stream to the terminal. Database migrations run automatically, and frontend and backend source
changes reload during development.

- Frontend: `http://localhost:3000`.
- Backend: `http://localhost:8000`.
- Voice WebSocket: `ws://localhost:8000/ws/conversation`.

### 5. Stop the application

Press `Ctrl+C` in the terminal running `./run-dev.sh` to stop the containers. To also remove
the containers and the project's default network, run:

```bash
docker compose -f docker-compose.dev.yml --env-file .env.dev down
```

Application data remains in `DATA_PATH`. See
[`Docker runtime`](specs/docker.instructions.md#development-topology) for container and networking details.

## Run tests and static checks

Tests and static checks run with Python and Node installed inside the repository. They do not require
the application containers. Backend tests use in-memory SQLite and mocked services.

### 1. Install the test toolchain

Supported hosts are macOS and glibc-based Linux, on arm64 or x86_64. You need Bash, curl, tar,
`shasum` or `sha256sum`, and network access. From the repository root:

```bash
./scripts/bootstrap.sh
```

Bootstrap installs the exact versions from `scripts/toolchain.env` and the pinned project dependencies.
Runtimes and caches are stored in `.local/`, Python dependencies in `.venv/`, and frontend dependencies
in `frontend/node_modules/`. These directories are ignored by Git.

### 2. Run checks

Use `scripts/local.sh` to run commands with the repository's toolchain:

```bash
# Targeted backend tests; disable the aggregate coverage threshold for focused runs
./scripts/local.sh backend python -m pytest tests/test_auth.py -v --no-cov

# Frontend tests and static checks
./scripts/local.sh frontend npm run test:run
./scripts/local.sh frontend npm run lint
./scripts/local.sh frontend ./node_modules/.bin/tsc --noEmit

# Format code
./scripts/format.sh

# Full pre-push validation, including formatting
./scripts/pre-push.sh
```

Use the local runner rather than global Python, Node, npm, or bare `npx`. Formatting and pre-push
commands use the same toolchain; they do not install dependencies. AI agents must obtain approval
before running checks or formatters and follow the failure-handling rules in `AGENTS.md`.

### Recreate the test environment

After moving the checkout, or to rebuild the Python environment and reinstall dependencies:

```bash
./scripts/bootstrap.sh --recreate
```

This replaces `.venv/` and reinstalls `frontend/node_modules/`, reusing cached downloads.
See [`Testing`](specs/testing.instructions.md) for toolchain, dependency, and CI details.
