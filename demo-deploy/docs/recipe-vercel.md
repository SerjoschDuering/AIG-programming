# Recipe — Vercel (frontend)

Vercel = a vending machine for websites. Push code, a live URL comes out. Free, no card.

## Steps
1. [vercel.com](https://vercel.com) → sign up with GitHub.
2. **Add New → Project** → import `AIG-programming`.
3. **Root Directory** → **Edit** → `demo-deploy/frontend`. (Monorepo — point it at the frontend.)
4. It auto-detects Vite (build `vite build`, output `dist`) and pnpm. Leave it.
5. **Environment Variables** → add `VITE_API_URL` = your backend URL, for **Production + Preview**.
6. **Deploy** → you get `your-app.vercel.app`.
7. Add that URL to the backend's `ALLOWED_ORIGINS` and redeploy the backend — or the browser blocks every call.

## Know this
- **`VITE_` = public.** It's baked into the browser code. Fine for a URL, never for a secret.
- **Changed the env var? Redeploy.** The value is frozen at build time.
- Every branch/PR gets its own **preview URL** free — that's your staging.
- No `vercel.json` needed here (no client-side router). Add one only if you add routing later.

Docs: vercel.com/docs/monorepos · vercel.com/docs/frameworks/frontend/vite
