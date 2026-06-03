# CLAUDE.md — rules for your coding agent

A teaching demo: one tiny app, deployed properly. Keep it that way.

## Shape
- `backend/` — FastAPI + SQLModel. SQLite locally, Postgres in prod (via `DATABASE_URL`).
- `frontend/` — Vite + React. Talks to the backend via `VITE_API_URL`.
- `examples/hello.html` — the smallest possible frontend.
- `docs/` — deploy recipes + concepts.

## Rules (don't break)
- Secrets live in `.env` (gitignored) and the host dashboard. NEVER commit a secret.
- NEVER put a real secret in a `VITE_` variable — those ship to the browser.
- The API key lives on the backend only. The browser never sees it.
- CORS: allow your frontend URL, never `"*"` in production.
- `main` is protected. Branch → PR → CI green → merge. No direct push.
- Keep files small, comments short, no jargon.
- Don't touch `render.yaml` / `railway.toml` unless you know why.

## Run locally
- backend: `cd backend && uvicorn app.main:app --reload`
- frontend: `cd frontend && pnpm install && pnpm dev`

## Ship
Follow `SHIP-CHECKLIST.md`. Tracks: Render+Neon, or Railway all-in-one. Frontend → Vercel.
