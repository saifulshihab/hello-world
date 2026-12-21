# SQL

Standard query language for relational databases — declarative, not general-purpose.

## Hello, World!

```sql
SELECT 'Hello, World!' AS greeting;
```

**File:** [`hello.sql`](hello.sql) · **Run:** `sqlite3 :memory: < hello.sql`

## How it works

- `SELECT` normally reads from a table, but without `FROM` it simply evaluates the expression and returns one row.
- `'Hello, World!'` is a string literal. SQL strings use single quotes; double quotes are for names such as columns.
- `AS greeting` names the result column.
- `sqlite3 :memory:` opens a temporary in-memory database, and `< hello.sql` feeds it the file. SQLite prints the result row without column headers by default, so you see just the text.
- Most databases accept this statement as it is. Older versions of Oracle need `FROM dual` at the end.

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
