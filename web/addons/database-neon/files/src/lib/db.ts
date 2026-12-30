import { neon, neonConfig } from '@neondatabase/serverless'
import { drizzle } from 'drizzle-orm/neon-http'
import { z } from 'zod'
import * as schema from '@/lib/db/schema'

const QUERY_TIMEOUT_MS = 10_000

// Queries run over fetch(), which Next.js may cache by SQL text and keep across deploys: reads would go stale.
neonConfig.fetchFunction = (url: string, init: RequestInit) =>
  fetch(url, { ...init, cache: 'no-store', signal: AbortSignal.timeout(QUERY_TIMEOUT_MS) })

/** Reads DATABASE_URL on first use, not at import, so a build needs no database. */
export function createDb() {
  const databaseUrl = z.url('DATABASE_URL is missing or not a URL').parse(process.env.DATABASE_URL)
  return drizzle(neon(databaseUrl), { schema })
}
