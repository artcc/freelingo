'use client'

// Fork addition: admin LLM settings (provider/base_url/model/api_key).
// Hot-applied server-side — no restart or rebuild needed to swap models.
// Labels are hardcoded English for now (i18n keys can be added later).

import { useEffect, useState } from 'react'
import { Loader2 } from 'lucide-react'

import { AdminNav } from '@/components/admin/AdminNav'
import { AdminPageHeader } from '@/components/admin/AdminShell'
import { apiFetch } from '@/lib/api'

interface LLMSettings {
  provider: string
  base_url: string
  model: string
  api_key_set: boolean
  api_key_last4: string
  source: string
  updated_at?: string | null
  usage_7d?: { source: string; model?: string | null; calls: number; tokens: number }[]
}

const PROVIDERS = ['ollama', 'openai', 'anthropic', 'deepseek'] as const

export default function AdminLLMPage() {
  const [settings, setSettings] = useState<LLMSettings | null>(null)
  const [provider, setProvider] = useState<string>('ollama')
  const [baseUrl, setBaseUrl] = useState('')
  const [model, setModel] = useState('')
  const [apiKey, setApiKey] = useState('')
  const [saving, setSaving] = useState(false)
  const [testing, setTesting] = useState(false)
  const [message, setMessage] = useState<string | null>(null)
  const [error, setError] = useState<string | null>(null)
  const [models, setModels] = useState<string[]>([])
  const [loadingModels, setLoadingModels] = useState(false)

  const [customModel, setCustomModel] = useState(false)

  useEffect(() => {
    apiFetch('/api/admin/llm-settings')
      .then(async (res) => {
        if (!res.ok) throw new Error(`HTTP ${res.status}`)
        const data: LLMSettings = await res.json()
        setSettings(data)
        setProvider(data.provider)
        setBaseUrl(data.base_url)
        setModel(data.model)
        // Pre-load the provider's model list so the dropdown is populated
        apiFetch('/api/admin/llm-settings/models', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ provider: data.provider, base_url: data.base_url, model: data.model }),
        })
          .then(async (r) => {
            if (!r.ok) return
            const d = await r.json()
            setModels(d.models ?? [])
          })
          .catch(() => {})
      })
      .catch((e) => setError(e instanceof Error ? e.message : 'Failed to load'))
  }, [])

  async function loadModels(overrides?: { provider?: string; baseUrl?: string }) {
    setLoadingModels(true)
    setError(null)
    try {
      const res = await apiFetch('/api/admin/llm-settings/models', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          provider: overrides?.provider ?? provider,
          base_url: overrides?.baseUrl ?? baseUrl,
          model,
          api_key: apiKey || null,
        }),
      })
      if (!res.ok) throw new Error(`HTTP ${res.status}: ${await res.text()}`)
      const data = await res.json()
      setModels(data.models ?? [])
      setMessage(`Loaded ${data.models?.length ?? 0} models from provider.`)
    } catch (e) {
      setError(e instanceof Error ? e.message : 'Failed to load models')
    } finally {
      setLoadingModels(false)
    }
  }

  async function resetToEnv() {
    setError(null)
    setMessage(null)
    try {
      const res = await apiFetch('/api/admin/llm-settings', { method: 'DELETE' })
      if (!res.ok) throw new Error(`HTTP ${res.status}: ${await res.text()}`)
      const data: LLMSettings = await res.json()
      setSettings(data)
      setProvider(data.provider)
      setBaseUrl(data.base_url)
      setModel(data.model)
      setApiKey('')
      setMessage('Reset to environment configuration.')
    } catch (e) {
      setError(e instanceof Error ? e.message : 'Reset failed')
    }
  }

  async function save() {
    setSaving(true)
    setError(null)
    setMessage(null)
    try {
      const res = await apiFetch('/api/admin/llm-settings', {
        method: 'PUT',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          provider,
          base_url: baseUrl,
          model,
          api_key: apiKey || null,
        }),
      })
      if (!res.ok) throw new Error(`HTTP ${res.status}: ${await res.text()}`)
      const data: LLMSettings = await res.json()
      setSettings(data)
      setApiKey('')
      setMessage('Saved — applied immediately, no restart needed.')
    } catch (e) {
      setError(e instanceof Error ? e.message : 'Save failed')
    } finally {
      setSaving(false)
    }
  }

  async function test() {
    setTesting(true)
    setError(null)
    setMessage(null)
    try {
      const res = await apiFetch('/api/admin/llm-settings/test', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ provider, base_url: baseUrl, model, api_key: apiKey || null }),
      })
      if (!res.ok) throw new Error(`HTTP ${res.status}: ${await res.text()}`)
      const data = await res.json()
      setMessage(`OK — ${data.provider}/${data.model} replied: ${data.reply}`)
    } catch (e) {
      setError(e instanceof Error ? e.message : 'Test failed')
    } finally {
      setTesting(false)
    }
  }

  const inputCls =
    'w-full rounded-md border border-fl-border bg-fl-surface px-3 py-2 text-sm text-fl-text'

  return (
    <div className="mx-auto max-w-3xl p-6">
      <AdminPageHeader title="LLM Settings" eyebrow="Provider, model and API key for the tutor — changes apply immediately" />
      <AdminNav />
      {!settings && !error && (
        <p className="flex items-center gap-2 text-sm text-fl-muted">
          <Loader2 className="h-4 w-4 animate-spin" /> Loading…
        </p>
      )}
      {error && <p className="border-fl-error/40 text-fl-error mb-4 rounded-md border px-3 py-2 text-sm">{error}</p>}
      {message && <p className="border-fl-success/40 text-fl-success mb-4 rounded-md border px-3 py-2 text-sm">{message}</p>}
      {settings && (
        <div className="flex flex-col gap-4">
          <label className="text-sm text-fl-muted">
            Source: {settings.source === 'db' ? 'database (admin-managed)' : 'environment (.env)'}
            {settings.updated_at ? ` · updated ${settings.updated_at}` : ''}
          </label>
          <label className="text-sm">
            Provider
            <select
              className={inputCls}
              value={provider}
              onChange={(e) => {
                setProvider(e.target.value)
                void loadModels({ provider: e.target.value })
              }}
            >
              {PROVIDERS.map((p) => (
                <option key={p} value={p}>
                  {p}
                </option>
              ))}
            </select>
          </label>
          <label className="text-sm">
            Base URL <span className="text-fl-muted">(ollama/openai-compatible endpoint; blank = provider default)</span>
            <input className={inputCls} value={baseUrl} onChange={(e) => setBaseUrl(e.target.value)} placeholder="https://opencode.ai/zen/go" />
          </label>
          <label className="text-sm">
            Model{' '}
            <button type="button" onClick={() => loadModels()} disabled={loadingModels} className="text-fl-accent underline disabled:opacity-50">
              {loadingModels ? 'loading…' : 'refresh from provider'}
            </button>
            <select
              className={inputCls}
              value={customModel ? '__custom__' : model}
              onChange={(e) => {
                if (e.target.value === '__custom__') setCustomModel(true)
                else {
                  setCustomModel(false)
                  setModel(e.target.value)
                }
              }}
            >
              {model && !models.includes(model) && !customModel && <option value={model}>{model} (current)</option>}
              {models.map((m) => (
                <option key={m} value={m}>
                  {m}
                </option>
              ))}
              <option value="__custom__">Custom…</option>
            </select>
            {customModel && (
              <input
                className={inputCls}
                value={model}
                onChange={(e) => setModel(e.target.value)}
                placeholder="muse-ember-1.1"
              />
            )}
          </label>
          {settings.usage_7d && settings.usage_7d.length > 0 && (
            <label className="text-sm text-fl-muted">
              Usage (7d): {settings.usage_7d.map((u) => `${u.source}/${u.model ?? 'unknown'} — ${u.calls} calls, ${u.tokens.toLocaleString()} tokens`).join(' · ')}
            </label>
          )}
          <label className="text-sm">
            API key{' '}
            <span className="text-fl-muted">
              {settings.api_key_set ? `(set, ••••${settings.api_key_last4} — leave blank to keep)` : '(not set)'}
            </span>
            <input
              className={inputCls}
              type="password"
              value={apiKey}
              onChange={(e) => setApiKey(e.target.value)}
              placeholder="Leave blank to keep current key"
              autoComplete="off"
            />
          </label>
          <div className="flex gap-2">
            <button
              onClick={save}
              disabled={saving || !model.trim()}
              className="rounded-md bg-fl-accent px-4 py-2 text-sm font-medium text-white disabled:opacity-50"
            >
              {saving ? 'Saving…' : 'Save & apply'}
            </button>
            <button
              onClick={test}
              disabled={testing}
              className="rounded-md border border-fl-border px-4 py-2 text-sm disabled:opacity-50"
            >
              {testing ? 'Testing…' : 'Test connection'}
            </button>
            <button
              onClick={resetToEnv}
              className="rounded-md border border-fl-border px-4 py-2 text-sm text-fl-muted disabled:opacity-50"
            >
              Reset to env
            </button>
          </div>
        </div>
      )}
    </div>
  )
}
