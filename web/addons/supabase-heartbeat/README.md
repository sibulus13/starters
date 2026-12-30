# Add-on: Supabase heartbeat

```mermaid
flowchart LR
  G["GitHub Actions,<br/>every 3 days"] -->|"GET with the anon key"| S["Supabase<br/>health address"] --> A["Project stays awake"]
```

Only needed for a Supabase project on the free tier, which pauses after about 7 days without activity. Neon and paid
Supabase projects do not need it. The original has run on one of our apps since 2026-06-27.

Run from the project root, with `STARTERS` set to the starters repo:

```bash
cp -r "$STARTERS/web/addons/supabase-heartbeat/files/." .
```

1. Put the workflow in the repo of the project it protects, so it is removed together with that project.
2. In the GitHub repo, set two Actions secrets: `SUPABASE_PING_URL` (`https://<project-ref>.supabase.co/auth/v1/health`)
   and `SUPABASE_PING_KEY` (the project's anon key).
3. Push to the default branch, run the workflow once by hand from the Actions tab, and check that it is green.
