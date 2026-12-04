# Woordenschat: Dutch vocabulary trainer

A standalone website with spaced repetition (FSRS-4.5) and 7,600 words, from B1 to near-native. It works in any browser. Your progress is saved on the device, and it can sync across devices through a private file in your GitHub account.

## Files

- `index.html`: the app
- `words.js`: the word bank (built from `src/`)
- `src/*.txt`: the word lists, one word per line: `word|article|type|English|Dutch sentence with [gap]|translation`
- `build.py`: checks the lists and rebuilds `words.js` (`python3 build.py --write`)

## Put it online (GitHub Pages, free)

1. Sign in at github.com. A free account is enough.
2. Click **New repository**. Name it `woordenschat`, choose **Public**, then click **Create repository**.
3. Click **uploading an existing file**. Drag in `index.html` and `words.js`, then click **Commit changes**.
4. Go to **Settings → Pages**. Under "Branch", choose `main` and `/ (root)`, then click **Save**.
5. After about a minute the site is live at `https://YOUR-USERNAME.github.io/woordenschat/`. Bookmark it, or use "Add to Home Screen" on your phone.

The code and word list are public. Your progress is not: it lives in a separate secret gist.

## Turn on sync (once per device)

1. Open the site and go to **Settings → Sync across devices**.
2. Click **Create a GitHub token**. Leave only “gist” ticked, set the expiration, and click **Generate token**.
3. Paste the token (it starts with `ghp_`) and click **Connect**. Use the same token on every device.

The token is stored only in that browser. A secret gist doesn't appear in public lists, but anyone who has its exact link can open it.

## Adding words later

Add lines to a file in `src/` (or make a new file whose first line is `#B1`, `#B2`, `#C1`, `#C2` or `#N`). Then run `python3 build.py --write` and upload the new `words.js`. Progress on existing words is kept.
