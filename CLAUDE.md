# Starters

deploymentTier: pre-traffic

This repo holds templates that new projects copy. Each one must stay runnable.

- Gate before every commit that changes a starter: `python scripts/check_starters.py` exits 0.
- A starter holds no secret, no product name and no `file:` link. `.env.example` holds names only.
- Every add-on is a `files/` folder plus a README. The check runs the README's `pnpm add` lines, so keep them exact.
- A default where existing apps disagree gets a row in `docs/DECISIONS.md`. Pin versions an existing app already builds with.
- How to copy and update: `README.md`.
