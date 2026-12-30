import { sql } from 'drizzle-orm'
import { NextResponse } from 'next/server'
import { createDb } from '@/lib/db'

export async function GET(): Promise<NextResponse> {
  try {
    await createDb().execute(sql`select 1`)
    return NextResponse.json({ status: 'ok', database: 'ok' })
  } catch (err: unknown) {
    console.error('[health] database check failed', err)
    return NextResponse.json({ status: 'degraded', database: 'unreachable' }, { status: 503 })
  }
}
