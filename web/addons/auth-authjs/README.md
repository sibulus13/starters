# Add-on: sign-in with Auth.js

```mermaid
flowchart LR
  V["Visitor opens<br/>/dashboard"] --> P["src/proxy.ts"]
  P -->|"signed in"| D["The page"]
  P -->|"not signed in"| S["Google or GitHub<br/>sign-in"] --> D
```

Run from the project root, with `STARTERS` set to the starters repo:

```bash
cp -r "$STARTERS/web/addons/auth-authjs/files/." .
pnpm add next-auth@5.0.0-beta.31
```

1. Add these lines to `.env.example`, and the real values to `.env.local` and the host. Generate the first with
   `npx auth secret`. A provider is offered only when both of its values are set.

   ```text
   AUTH_SECRET=
   AUTH_GOOGLE_ID=
   AUTH_GOOGLE_SECRET=
   AUTH_GITHUB_ID=
   AUTH_GITHUB_SECRET=
   ```

2. Register the callback address with each provider: `https://<domain>/api/auth/callback/google` or `/github`.
3. Outside Vercel, also set `AUTH_TRUST_HOST=true` when the app runs with `pnpm start`.
4. Set the paths that need sign-in in the `matcher` of `src/proxy.ts`. The starter protects `/dashboard`.
5. Create the page behind sign-in, `src/app/dashboard/page.tsx`: the add-on protects the path but ships no page.
6. Run `pnpm gate`. No credentials are needed to build or test; without them every protected path redirects to sign-in.
7. Start the app and open `/api/auth/signin`. `/api/health` does not check sign-in: with `AUTH_SECRET` missing it
   still answers 200 while sign-in answers 500.

The user is held in a signed cookie, so this add-on needs no database.
