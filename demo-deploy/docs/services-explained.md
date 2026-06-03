# Services explained

## FastAPI — your app's waiter
FastAPI is the Python code on the server. Think **waiter**: the browser calls out an order, the waiter takes it to the kitchen (your logic / database), brings back a response.

Each **route** (endpoint) is one order the waiter knows:
```
GET  /items      → give me all notes
POST /items      → save a new note
GET  /health     → are you alive?
```
`GET` = fetch. `POST` = send something new. That's most of it.

## SQLite vs Postgres
| | SQLite | Postgres |
|---|---|---|
| Lives in | one file on disk | a separate, always-on server |
| Good for | your laptop, testing | production, real users |
| Many writers | no | yes |

**Analogy:** SQLite is a **notebook in your bag** — fine when only you use it. Postgres is a **library with a front desk** — many people, at once, safely.

**The gotcha that bites everyone:** free hosts wipe their disk on every redeploy. A SQLite file lives on that disk → **your data vanishes on the next push**. That's *why* production uses Postgres on a separate server (e.g. Neon) — it lives outside the app and survives.

**Rule of thumb:** SQLite on your laptop, Postgres everywhere else.
