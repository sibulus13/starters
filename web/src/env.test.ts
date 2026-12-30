import { afterEach, beforeEach, expect, it, vi } from 'vitest'

beforeEach(() => vi.resetModules())
afterEach(() => vi.unstubAllEnvs())

it('treats an empty value as not set and uses the default', async () => {
  vi.stubEnv('NEXT_PUBLIC_APP_URL', '')

  const { env } = await import('./env')

  expect(env.NEXT_PUBLIC_APP_URL).toBe('http://localhost:3000')
})

it('refuses to load with an invalid value', async () => {
  vi.stubEnv('NEXT_PUBLIC_APP_URL', 'not-a-url')

  await expect(import('./env')).rejects.toThrow('NEXT_PUBLIC_APP_URL')
})
