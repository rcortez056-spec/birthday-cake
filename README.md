# birthday-cake 🎂

[![test](https://github.com/rcortez056-spec/birthday-cake/actions/workflows/test.yml/badge.svg)](https://github.com/rcortez056-spec/birthday-cake/actions/workflows/test.yml)

A cake with one candle for every repo you have, so you can see at a glance which ones are broken.

**See it:** https://rcortez056-spec.github.io/birthday-cake/

| Candle | Meaning |
|---|---|
| 🕯️ Lit | The latest run of every workflow passed |
| 💨 Smoking | At least one workflow's latest run failed |
| Unlit | No finished runs |

Click a candle to open its repo. It covers public repos, skipping forks and archived ones.

## Get your own

1. Fork this repo.
2. Settings → Pages → Source: **GitHub Actions**.
3. Actions tab → enable workflows → **bake** → Run workflow.

Your cake is at `https://<your-username>.github.io/birthday-cake/` and rebakes every day.

## Run it locally

```
python build.py <username>
python -m http.server
```

Python standard library only.

## Support

Shared as is. I don't offer free support.
