import { pgTable, text, timestamp, uuid } from 'drizzle-orm/pg-core'

// Example table: replace it with the first real one.
export const items = pgTable('items', {
  id: uuid('id').primaryKey().defaultRandom(),
  title: text('title').notNull(),
  createdAt: timestamp('created_at', { withTimezone: true }).notNull().defaultNow(),
})
