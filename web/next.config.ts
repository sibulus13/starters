import type { NextConfig } from 'next'
// Imported for its side effect: a bad env value stops the build and the server, not a page later.
import './src/env'

const nextConfig: NextConfig = {
  turbopack: { root: process.cwd() },
}

export default nextConfig
