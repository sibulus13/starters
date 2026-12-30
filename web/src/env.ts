import { z } from 'zod'

const schema = z.object({
  NEXT_PUBLIC_APP_URL: z.url().default('http://localhost:3000'),
})

// Each variable is named in full because Next.js inlines NEXT_PUBLIC_ values by exact text.
export const env = schema.parse({
  NEXT_PUBLIC_APP_URL: process.env.NEXT_PUBLIC_APP_URL || undefined,
})
