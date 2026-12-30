export default function HomePage() {
  return (
    <main className="mx-auto max-w-2xl px-6 py-24">
      <h1 className="text-4xl font-bold tracking-tight">New project</h1>
      <p className="mt-4 text-lg text-slate-600">
        The starter is running. Fill in docs/POC.md, then replace this page with the first use case.
      </p>
      <a className="mt-8 inline-block font-medium text-sky-700 underline" href="/api/health">
        Health check
      </a>
    </main>
  )
}
