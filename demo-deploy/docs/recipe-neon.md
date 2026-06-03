# Recipe — Neon (free Postgres)

Neon = a database that sleeps after 5 min idle and wakes in ~½ second. Free forever, no card, no expiry.

## What you get (free)
0.5 GB storage · enough compute to run all month · sleeps after 5 min, wakes in ~500 ms.

## Steps
1. [neon.com](https://neon.com) → sign up. A project + database (`neondb`) is made for you.
2. Click **Connect** → keep the **Pooled** tab → copy the whole string:
   ```
   postgresql://user:pw@ep-xxx-pooler.eu-central-1.aws.neon.tech/neondb?sslmode=require&channel_binding=require
   ```
   Copy **all of it**, including `?sslmode=require&channel_binding=require` — drop that tail and the connection is refused.
3. Paste it as `DATABASE_URL` in Render (Environment) or Railway (Variables).
4. Deploy. The app turns `postgresql://` into the right driver automatically — you change nothing.

## Know this
- **First request after idle is ~500 ms slower** (waking up). Normal.
- **Keep the `?sslmode=...` tail.** Never trim the end of the URL.
- The **Pooled** string is right for the app. Use the **Direct** one only if you later add database migrations.

Docs: neon.com/docs/connect/connect-from-any-app · neon.com/docs/connect/connection-pooling
