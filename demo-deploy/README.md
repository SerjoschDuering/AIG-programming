# demo-deploy

The smallest real app, shipped the right way.
A note-taker: type a note → it saves → refresh → still there.

## What's inside
| Folder | What |
|---|---|
| `backend/` | FastAPI API. SQLite on your laptop, Postgres in prod. Holds the secret. |
| `frontend/` | Vite + React. One box, one button. Calls the backend. |
| `examples/hello.html` | The smallest possible frontend — one file, one fetch. |
| `docs/` | Recipes (Render · Railway · Neon · Vercel · CI) + concepts (FastAPI · SQLite/Postgres · S3). |

## Run it locally
Two terminals.

**Backend**
```bash
cd backend
python -m venv .venv && source .venv/bin/activate
pip install -r requirements-dev.txt
uvicorn app.main:app --reload      # http://localhost:8000
```

**Frontend**
```bash
cd frontend
pnpm install
pnpm dev                           # http://localhost:5173
```
Type a note, save, refresh. Still there.

## Secrets
- Copy each `.env.example` → `.env` (gitignored), fill it in.
- Backend: `DATABASE_URL`, `ALLOWED_ORIGINS`, `INFRARED_API_KEY`.
- Frontend: `VITE_API_URL` (PUBLIC — never a secret).

## Ship it
Follow **[SHIP-CHECKLIST.md](SHIP-CHECKLIST.md)**. Two tracks:
- **Render + Neon** — free, no card → `docs/recipe-render.md` + `docs/recipe-neon.md`
- **Railway** — all-in-one (backend + Postgres) → `docs/recipe-railway.md`

Frontend → Vercel (`docs/recipe-vercel.md`). Branches + CI → `docs/recipe-github-cicd.md`.

_Live URL goes here once deployed (added during the session)._
