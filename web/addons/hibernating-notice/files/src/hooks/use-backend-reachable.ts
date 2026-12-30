import { useEffect, useState } from 'react'

const DEFAULT_TIMEOUT_MS = 5000

export type BackendStatus = 'checking' | 'reachable' | 'unreachable'

/**
 * Asks a Supabase backend once whether it is awake. A paused free-tier project no longer
 * resolves in DNS, so the fetch rejects.
 */
export function useBackendReachable(
  url: string,
  anonKey: string,
  timeoutMs = DEFAULT_TIMEOUT_MS
): BackendStatus {
  const [status, setStatus] = useState<BackendStatus>('checking')

  useEffect(() => {
    const check = async () => {
      try {
        const response = await fetch(`${url}/auth/v1/health`, {
          headers: { apikey: anonKey },
          mode: 'cors',
          signal: AbortSignal.timeout(timeoutMs),
        })
        if (!response.ok) console.warn('[backend.health]', `health answered ${response.status}`)
        setStatus(response.ok ? 'reachable' : 'unreachable')
      } catch (err: unknown) {
        console.warn('[backend.health]', err instanceof Error ? err.message : 'unknown')
        setStatus('unreachable')
      }
    }
    void check()
  }, [url, anonKey, timeoutMs])

  return status
}
