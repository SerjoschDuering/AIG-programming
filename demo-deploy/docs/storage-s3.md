# Object storage & S3 buckets

## The pattern
A **bucket** is a warehouse for files. One rule:

> **Big file → bucket. The file's URL → database.**

Never stuff a 4 MB image or a GeoJSON into a database row. Databases are for small structured things (ids, names, numbers). Big stuff goes in the bucket; the row just keeps the link.
```
DB row:  { id: 7, name: "heatmap_june", url: "https://bucket.../heatmap_june.png" }
Bucket:  heatmap_june.png   ← the actual 6 MB file lives here
```
This is how real apps work — including infrared.city: metadata in Postgres, heavy files in object storage.

## Presigned URLs
A file can stay private (no public link). A **presigned URL** is a temporary, expiring link the server hands out on request — like a time-limited wristband through the back door. Set the expiry (say 15 min), give it to the browser, it can upload/download that one file. After expiry it stops working.

## Do you need it?
Yes if your app: lets users upload files · generates result files (GeoJSON, CSV, renders) · stores anything over ~100 KB per record.

## Options in 2026
- **Cloudflare R2** — **10 GB free forever, zero egress fees** (downloads cost nothing). Best default.
- **AWS S3** — the original. 5 GB free for 12 months (older accounts), then pay-as-you-go + egress fees. Pick if you're already on AWS.
- **Supabase Storage** — 1 GB free, 50 MB/file. Handy if you already use Supabase.

**One-line pick:** start with **R2** — most generous, no surprise egress bills.
