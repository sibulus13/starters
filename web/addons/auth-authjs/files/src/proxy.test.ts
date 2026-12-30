import { NextRequest } from 'next/server'
import { expect, it, vi } from 'vitest'

// Auth.js passes the session to the wrapped function; the test plays that part.
vi.mock('@/auth', () => ({ auth: (handler: unknown) => handler }))

const { proxy } = await import('./proxy')

function visit(session: unknown) {
  const request = Object.assign(new NextRequest('https://app.test/dashboard'), { auth: session })
  return (proxy as unknown as (r: NextRequest) => Response | undefined)(request)
}

it('lets a signed-in user through', () => {
  expect(visit({ user: { id: '1' } })).toBeUndefined()
})

// With AUTH_SECRET missing, Auth.js hands over an error object instead of a session.
it.each([null, { message: 'There was a problem with the server configuration.' }])(
  'sends a visitor without a user to sign in (%o)',
  (session) => {
    const location = visit(session)?.headers.get('location')

    expect(location).toBe('https://app.test/api/auth/signin?callbackUrl=%2Fdashboard')
  }
)
