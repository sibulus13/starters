import { NextResponse } from 'next/server'
import { auth } from '@/auth'

export const proxy = auth((request) => {
  // Check .user, not the session: with AUTH_SECRET missing, Auth.js passes an error object here.
  if (request.auth?.user) return
  const signIn = new URL('/api/auth/signin', request.nextUrl)
  signIn.searchParams.set('callbackUrl', request.nextUrl.pathname + request.nextUrl.search)
  return NextResponse.redirect(signIn)
})

// Only these paths need a signed-in user.
export const config = { matcher: ['/dashboard/:path*'] }
