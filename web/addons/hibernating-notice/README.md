# Add-on: hibernating notice

```mermaid
flowchart LR
  P["Page"] --> H["useBackendReachable"]
  H -->|"reachable"| F["The normal form"]
  H -->|"unreachable"| N["ProjectHibernating"]
```

For a portfolio project whose free-tier Supabase backend sleeps: visitors see a notice instead of a broken form.

Run from the project root, with `STARTERS` set to the starters repo:

```bash
cp -r "$STARTERS/web/addons/hibernating-notice/files/." .
pnpm add -D @testing-library/react@16.3.2 jsdom@29.1.1
```

1. In the client component that needs the backend, call the hook and show the notice:

   ```tsx
   const status = useBackendReachable(supabaseUrl, supabaseAnonKey)
   if (status === 'unreachable') {
     return <ProjectHibernating projectName="My app" contactEmail="me@example.com" learnMoreHref="/about" />
   }
   ```

2. Keep the form disabled until `status` is `'reachable'`.
3. Run `pnpm gate`.
