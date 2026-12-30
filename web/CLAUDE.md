# New project (web)

deploymentTier: pre-traffic

Read `docs/STATE.md` first. No product code before `docs/POC.md` is filled in.

| Part | Choice |
|---|---|
| Framework | Next.js 16 App Router, React 19, TypeScript strict |
| Styling | Tailwind 4 |
| Validation | zod 4; env values only through `src/env.ts` (add-ons read theirs on first use, in `src/lib/db.ts` and `src/auth.ts`, so a build needs no credentials) |
| Tests | Vitest 4, `src/**/*.test.ts(x)` |
| Packages | pnpm |

- Gate before every commit: `pnpm gate` (typecheck, lint, test, build). CI runs the same.
- `/api/health` must query what the app depends on, not only answer.
- Never run `vercel env pull` over `.env.local`: pull to another file and copy what is missing.
- Decisions: `docs/DECISIONS.md`. Work items: `docs/work/`. Later starter updates: `.starter.json` names the commit.
