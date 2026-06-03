# Recipe — Railway (backend + Postgres, all in one)

Railway = a server-in-a-box. Push code, it runs it, gives a URL. Backend and database on one platform. $5 free credit, no card — a 2-day class costs cents.

## Steps
1. [railway.com](https://railway.com) → sign up with GitHub.
2. **New Project** → **Deploy from GitHub repo** → `AIG-programming`.
3. Click the service → **Settings** → **Root Directory** = `demo-deploy/backend`. (Monorepo — point Railway at the backend folder.)
4. Railway reads `railway.toml` (already in the repo) for the start command + health check.
5. **+ New** → **Database** → **PostgreSQL**.
6. Backend service → **Variables** → add:
   - `DATABASE_URL` = `${{Postgres.DATABASE_URL}}`  (a live pointer to the DB)
   - `ALLOWED_ORIGINS` = your frontend URL
   - `INFRARED_API_KEY` = your key
7. **Settings → Networking → Generate Domain** → open the URL + `/health`.

## Know this
- **Start command must be explicit** (it's in `railway.toml`) — autodetect guesses wrong for our folder layout.
- **Must bind to `$PORT`** (the toml does). Hardcoding a port = silent failure.
- Reference syntax uses the service name: `${{Postgres.DATABASE_URL}}`. Rename the DB → update the name.
- Fresh accounts can have restricted networking ("Limited Trial") — phone-verify to unlock.

Docs: docs.railway.com/reference/config-as-code · docs.railway.com/guides/postgresql
