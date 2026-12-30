# New service (Python)

deploymentTier: pre-traffic

Read `docs/STATE.md` first. No product code before `docs/POC.md` is filled in.

| Part | Choice |
|---|---|
| Language | Python 3.12, `src` layout, `pyproject.toml` |
| Boundary | pydantic models in `contracts.py`; env values only through `settings.py` |
| Tests and lint | pytest, ruff |

- Gate before every commit: `python -m ruff check .` and `python -m pytest`, in `.venv`.
- Tests never touch the network. Every subprocess and network call has a timeout.
- Decisions: `docs/DECISIONS.md`. Work items: `docs/work/`. Later starter updates: `.starter.json` names the commit.
