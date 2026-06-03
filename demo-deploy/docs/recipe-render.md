# Recipe — Render (backend)

Render = a kitchen for your code. It reads `render.yaml`, installs the packages, starts the server, gives it a door number (`$PORT`). Free, no credit card.

## Steps
1. Have your Neon `DATABASE_URL` ready (see `recipe-neon.md`).
2. [dashboard.render.com](https://dashboard.render.com) → **New** → **Blueprint** → connect GitHub → pick `AIG-programming`. Render finds `render.yaml` at the repo root.
3. It asks for 3 secrets — fill them in:

   | Key | Value |
   |---|---|
   | `DATABASE_URL` | your Neon string |
   | `ALLOWED_ORIGINS` | your Vercel URL (or `*` while testing) |
   | `INFRARED_API_KEY` | your key |

4. **Apply**. Build ~1–2 min. Green **Live** badge → open `/health` → `{"status":"ok"}`.
5. Every push to `main` redeploys automatically.

## Know this
- **First hit after 15 min idle is slow (~60 s).** Free tier sleeps, then wakes. Normal.
- **750 free hours/month** — one service all month ≈ fine. Don't spin up extras.
- **Skip Render's free Postgres** — it self-deletes after 30 days. Use Neon.
- Change a secret later: service → **Environment** → edit → **Save, rebuild, and deploy**.

Docs: render.com/docs/blueprint-spec · render.com/docs/free
