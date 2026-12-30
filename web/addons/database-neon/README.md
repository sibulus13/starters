# Add-on: Neon database with Drizzle

```mermaid
flowchart LR
  R["/api/health"] -->|"select 1"| D["createDb()"] -->|"HTTP query,<br/>never cached"| N["Neon Postgres"]
```

Run from the project root, with `STARTERS` set to the starters repo:

```bash
cp -r "$STARTERS/web/addons/database-neon/files/." .
pnpm add drizzle-orm@0.45.2 @neondatabase/serverless@1.1.0
```

1. The copy replaces `src/app/api/health/route.ts` and its test: the route now runs one query, and answers 503 when it fails.
2. Add the line `DATABASE_URL=` to `.env.example`, and the real value to `.env.local` and the host.
3. Run `pnpm gate`. No database is needed to build or test: `DATABASE_URL` is read on the first query.
4. Start the app and open `/api/health`: it must answer 200 with `"database":"ok"`.
5. Replace the example table in `src/lib/db/schema.ts`.

To try the example table in a POC, paste this into Neon's SQL editor (it matches `src/lib/db/schema.ts`):

```sql
create table if not exists items (
  id uuid primary key default gen_random_uuid(),
  title text not null,
  created_at timestamptz not null default now()
);
```

Not included: a migration tool. Pick one with the first real table (`drizzle-kit` is Drizzle's own) and record it in
`docs/DECISIONS.md`.
