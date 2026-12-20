# SQL

Standard query language for relational databases — declarative, not general-purpose.

## Hello, World!

```sql
SELECT 'Hello, World!' AS greeting;
```

**File:** [`hello.sql`](hello.sql) · **Run:** `sqlite3 :memory: < hello.sql`

## What you can build

- **Database queries & reports** — SELECT, joins, aggregations
- **Schema design & data modeling** — tables, constraints, indexes
- **Stored procedures & triggers** — business logic inside databases
- **Data pipelines & analytics** — PostgreSQL, MySQL, SQLite, BigQuery

## Good to know

- **Paradigm:** declarative, set-based
- **Typing:** static-ish per column (varies by database)
- **Toolchain:** any relational database — [PostgreSQL](https://www.postgresql.org), [SQLite](https://sqlite.org)
- **Known for:** relational databases, joins, ACID transactions

## Links

- [PostgreSQL documentation](https://www.postgresql.org/docs/) · [SQLite documentation](https://sqlite.org/docs.html)
