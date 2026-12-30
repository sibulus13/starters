import { afterEach, expect, it, vi } from 'vitest'
import { GET } from './route'

const fetchStub = vi.fn()

function stubDatabase() {
  vi.stubEnv('DATABASE_URL', 'postgresql://user:pass@db.test/app')
  vi.stubGlobal('fetch', fetchStub)
}

afterEach(() => {
  vi.unstubAllEnvs()
  vi.unstubAllGlobals()
  vi.restoreAllMocks()
  fetchStub.mockReset()
})

it('reports ok only after a live, uncached query', async () => {
  stubDatabase()
  fetchStub.mockResolvedValue(Response.json({ command: 'SELECT', rowCount: 1, fields: [], rows: [] }))

  const response = await GET()

  expect(response.status).toBe(200)
  expect(fetchStub.mock.calls[0][1]).toMatchObject({ cache: 'no-store', signal: expect.any(AbortSignal) })
})

it('answers 503 when the database cannot be reached', async () => {
  vi.spyOn(console, 'error').mockImplementation(() => {})
  stubDatabase()
  fetchStub.mockRejectedValue(new TypeError('fetch failed'))

  const response = await GET()

  expect(response.status).toBe(503)
  expect(await response.json()).toEqual({ status: 'degraded', database: 'unreachable' })
})
