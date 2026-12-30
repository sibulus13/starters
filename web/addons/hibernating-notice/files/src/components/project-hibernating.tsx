import Link from 'next/link'

interface ProjectHibernatingProps {
  projectName: string
  contactEmail: string
  learnMoreHref: string
}

export function ProjectHibernating({ projectName, contactEmail, learnMoreHref }: ProjectHibernatingProps) {
  const subject = encodeURIComponent(`Please switch ${projectName} on`)

  return (
    <div className="space-y-8 text-center">
      <div className="space-y-3">
        <h2 className="text-3xl font-bold">This project is currently hibernating</h2>
        <p className="text-lg text-slate-600">
          {`${projectName} is a portfolio project, so its database sleeps when nobody is using it. Send me a message and I'll switch it on.`}
        </p>
      </div>

      <div className="space-y-3">
        <a
          href={`mailto:${contactEmail}?subject=${subject}`}
          className="block w-full rounded-xl bg-sky-700 px-6 py-3 font-semibold text-white hover:bg-sky-800"
        >
          Ask me to switch it on
        </a>
        <p className="text-sm text-slate-600">{contactEmail}</p>
      </div>

      <Link href={learnMoreHref} className="inline-block text-sky-700 underline">
        See what it does
      </Link>
    </div>
  )
}
