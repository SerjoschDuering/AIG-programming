# Recipe — GitHub: branches, CI, protection

## Two branches
- `staging` = rough draft. Push freely; the preview URL updates.
- `main` = the printed handout. Protected. Only reached through a PR with a green check.

## What CI does (automatic)
On every push/PR, GitHub spins up a fresh machine and runs:
- **backend:** `pip install -r requirements-dev.txt` → `pytest`
- **frontend:** `pnpm install` → `pnpm build`

Red ✗ = something broke; the PR can't merge until it's green. The whole thing is one file: `.github/workflows/ci.yml`.

## The normal loop
```bash
git checkout -b my-thing      # branch
# ...edit...
git commit -am "my change"    # save
git push origin my-thing      # send up
# open a PR on github.com → wait for the green check → merge
```

## Protect main (owner, once)
Install the GitHub CLI ([cli.github.com](https://cli.github.com)), then:
```bash
gh api repos/USER/AIG-programming/branches/main/protection \
  --method PUT -H "Accept: application/vnd.github+json" --input - <<'EOF'
{
  "required_status_checks": { "strict": false, "contexts": ["CI pass"] },
  "enforce_admins": false,
  "required_pull_request_reviews": { "required_approving_review_count": 0 },
  "restrictions": null,
  "allow_force_pushes": false,
  "allow_deletions": false
}
EOF
```
Now a direct push to `main` is rejected. Only way in: branch → PR → green → merge.

## Gotchas
- `"CI pass"` must match the job name exactly (case-sensitive).
- Commit `pnpm-lock.yaml`, or the cache breaks.
- Pushing workflow files needs the `workflow` token scope.
- **Path filters can deadlock required checks.** If you add `paths: [demo-deploy/**]` and a PR only edits the root README, the check never runs and the PR is stuck "waiting". We avoid this by not filtering. Modern alternative to the command above: repo **Rulesets** (Settings → Rules).

Docs: docs.github.com/actions · docs.github.com/repositories/configuring-branches-and-merges-in-your-repository
