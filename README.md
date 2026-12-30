# Starters

```mermaid
flowchart LR
  S["Starter folder<br/>web or python"] -->|"copy + stamp"| P["New project"]
  A["Web add-ons"] -->|"copy when needed"| P
  S -->|"diff since the<br/>stamped commit"| U["Later updates,<br/>ported by hand"] --> P
```

Small, working starting points for new projects: one web app, one Python service, and four optional web add-ons. Copy one, fill in `docs/POC.md`, build the first use case. Each starter ships with tests, a gate command, CI and instructions for coding agents (`CLAUDE.md`).

| Starter | Stack | Add-ons |
|---|---|---|
| `web/` | Next.js 16, React 19, TypeScript strict, Tailwind 4, zod 4, Vitest 4, pnpm 9 | `database-neon`, `auth-authjs`, `supabase-heartbeat`, `hibernating-notice` in `web/addons/` |
| `python/` | Python 3.12, pydantic 2, pytest, ruff, setuptools with a `src` layout | none |

## Copy a starter

Clone this repo once, then run this from the new project's empty folder (Git Bash, macOS or Linux shell):

```bash
git clone https://github.com/sibulus13/starters.git ~/starters   # once
STARTERS=~/starters
STARTER=web   # or python
git -C "$STARTERS" archive "HEAD:$STARTER" -- . ':!addons' | tar -x
git init -b main   # CI runs on main
printf '{ "starter": "%s", "commit": "%s", "addons": [] }\n' "$STARTER" "$(git -C "$STARTERS" rev-parse HEAD)" > .starter.json
```

1. Rename. Web: `name` in `package.json`, and the title and description in `src/app/layout.tsx`. Python: the folder
   `src/starter_service`, and every `starter_service` and `starter-service` in the files.
2. Web: `pnpm install`, then `pnpm gate`. Python: `python -m venv .venv`, `.venv/Scripts/python -m pip install -e ".[dev]"`,
   then `.venv/Scripts/python -m pytest`.
3. Web add-ons: follow the README in each `web/addons/<name>/`, and add its name to `addons` in `.starter.json`.

## Pick up later updates

`.starter.json` records the starter and the commit it was copied from. To see what changed since:

```bash
git -C ~/starters pull
git -C ~/starters diff <commit>..HEAD -- web
```

Port what you want by hand, then set `commit` to the new one.

## Check this repo

```bash
pip install -r requirements.txt
python scripts/check_starters.py
```

It copies each starter to a temp folder, installs it, runs its gate, starts the web app and applies every add-on. Run it
before each commit that changes a starter. `python -m pytest tests` also tests the check itself.
Why each default was chosen: `docs/DECISIONS.md`. Licence: MIT (`LICENSE`).
