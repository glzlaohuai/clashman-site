# ClashMan website

Static site for [ClashMan](https://clashman.hiimobapps.cn/): landing page, privacy policy and support, in English (`/`) and Simplified Chinese (`/zh/`). Served by GitHub Pages from `main`; custom domain via `CNAME`.

```sh
python3 tools/build.py   # regenerate every page
```

- `tools/build.py` holds all text and settings: set `APP_STORE_URL` once the app is public (until then the button says "coming soon"), and update `UPDATED` when the privacy policy changes.
- The App Store listing links here: support (`/support.html`), marketing (`/`) and privacy policy (`/privacy.html`, `/zh/privacy.html`).

No analytics, cookies or third-party requests.
