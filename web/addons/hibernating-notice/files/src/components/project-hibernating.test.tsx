// @vitest-environment jsdom
import { cleanup, render, screen } from '@testing-library/react'
import { afterEach, expect, it } from 'vitest'
import { ProjectHibernating } from './project-hibernating'

afterEach(cleanup)

it('names the project and offers a prefilled email and a link to learn more', () => {
  render(<ProjectHibernating projectName="Demo App" contactEmail="owner@example.com" learnMoreHref="/about" />)

  expect(screen.getByText(/^Demo App is a portfolio project/)).toBeTruthy()
  expect(screen.getByRole('link', { name: 'Ask me to switch it on' }).getAttribute('href')).toBe(
    'mailto:owner@example.com?subject=Please%20switch%20Demo%20App%20on'
  )
  expect(screen.getByRole('link', { name: 'See what it does' }).getAttribute('href')).toBe('/about')
})
