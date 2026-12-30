// @vitest-environment jsdom
import { cleanup, renderHook, waitFor } from '@testing-library/react'
import { afterEach, beforeEach, expect, it, vi } from 'vitest'
import { useBackendReachable } from './use-backend-reachable'

const URL_BASE = 'https://backend.test'
const ANON_KEY = 'anon-key'
const SHORT_TIMEOUT_MS = 20

const mockFetch = vi.fn()

beforeEach(() => {
  mockFetch.mockReset()
  vi.stubGlobal('fetch', mockFetch)
  vi.spyOn(console, 'warn').mockImplementation(() => {})
})

afterEach(() => {
  cleanup()
  vi.unstubAllGlobals()
  vi.restoreAllMocks()
})

it('is checking, then reachable on a 200 from the health endpoint', async () => {
  mockFetch.mockResolvedValue({ ok: true, status: 200 })
  const { result } = renderHook(() => useBackendReachable(URL_BASE, ANON_KEY))

  expect(result.current).toBe('checking')
  await waitFor(() => expect(result.current).toBe('reachable'))
  expect(mockFetch).toHaveBeenCalledWith(`${URL_BASE}/auth/v1/health`, {
    headers: { apikey: ANON_KEY },
    mode: 'cors',
    signal: expect.any(AbortSignal),
  })
})

it('is unreachable on a rejected fetch, with no retry', async () => {
  mockFetch.mockRejectedValue(new TypeError('Failed to fetch'))
  const { result } = renderHook(() => useBackendReachable(URL_BASE, ANON_KEY))

  await waitFor(() => expect(result.current).toBe('unreachable'))
  expect(mockFetch).toHaveBeenCalledTimes(1)
})

it.each([401, 503])('is unreachable on a %i response', async (status) => {
  mockFetch.mockResolvedValue({ ok: false, status })
  const { result } = renderHook(() => useBackendReachable(URL_BASE, ANON_KEY))

  await waitFor(() => expect(result.current).toBe('unreachable'))
  // A wrong or rotated key on an awake backend must not look like a silent sleep.
  expect(console.warn).toHaveBeenCalledWith('[backend.health]', expect.stringContaining(String(status)))
})

it('is unreachable when the backend never answers within the timeout', async () => {
  mockFetch.mockImplementation(
    (_url: string, { signal }: RequestInit) =>
      new Promise((_resolve, reject) => {
        signal!.addEventListener('abort', () => reject(signal!.reason))
      })
  )
  const { result } = renderHook(() => useBackendReachable(URL_BASE, ANON_KEY, SHORT_TIMEOUT_MS))

  await waitFor(() => expect(result.current).toBe('unreachable'))
})
