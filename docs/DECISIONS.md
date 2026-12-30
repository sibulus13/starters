# Decisions

```mermaid
flowchart LR
  D["Existing apps disagree"] --> C["One default per row,<br/>assumed"] --> R["Revisit when the<br/>trigger happens"]
```

The counts come from an audit of 14 existing Next.js apps and 9 services (2026-12-29).

| id | date | decision | status | rationale | revisit-when |
|---|---|---|---|---|---|
| D-1 | 2026-12-29 | Next.js 16 with React 19, pinned to versions an existing app builds with (16.2.9, 19.2.4) | assumed | Largest group (6 of 14 apps, the newer ones); a known working set | Next 17 ships, or a security fix lands above 16.2.9 |
| D-2 | 2026-12-29 | Tailwind 4 | assumed | What the newer apps use; Tailwind 3 with the current shadcn tool broke a palette | A needed UI library supports only 3 |
| D-3 | 2026-12-29 | Vitest, not Jest | assumed | 8 apps against 3 | A project needs a Jest-only tool |
| D-4 | 2026-12-29 | Neon with Drizzle, as an add-on | assumed | Neon wakes itself after idling, with no manual resume; a proof of concept often needs no database | The first project that needs Supabase features (realtime, storage, scheduling) |
| D-5 | 2026-12-29 | Auth.js 5 beta, as an add-on | assumed | Both newest sign-in apps use this exact beta | Auth.js 5 stable ships, or the beta stops getting fixes |
| D-6 | 2026-12-29 | pnpm 9.15.9, set in `packageManager` | assumed | Majority of existing apps | The machine moves to pnpm 10 |
| D-7 | 2026-12-29 | CI runs Node 22, although the development machine has Node 20 | assumed | Vercel deprecated Node 20 on 2026-10-01 | The development machine moves to 22 or later |
| D-8 | 2026-12-29 | No drizzle-kit in the database add-on | assumed | No existing app uses it, and new dependencies were ruled out for v1 | The first project creates a real table |
