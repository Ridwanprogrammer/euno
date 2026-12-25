# Desktop app (Electron)

The same Vite/React app builds a Windows desktop app with Electron. No Next.js or Android tooling is needed.

## Commands

| Task | Command | Output |
|---|---|---|
| Web dev | `npm run dev` | browser at `127.0.0.1:5173` |
| Desktop dev (hot reload) | `npm run electron:dev` | Electron window + Vite dev server |
| Test packaged folder | `npm run electron:build:dir` | `release/desktop/win-unpacked/` |
| Windows installer + portable | `npm run electron:build` | `release/desktop/` (`.exe`) |

## How it works

- `electron/main.cjs` creates the native window and loads the app.
- In development it loads `http://127.0.0.1:5173`.
- In packaged builds it serves `dist/` from a local HTTP origin (`http://127.0.0.1:<free port>`). Appwrite rejects custom schemes such as `euno://`, so a local origin is used instead.
- `electron/preload.cjs` exposes only `window.eunoDesktop` — no Node APIs.
- `base: './'` in `vite.config.js` keeps built assets relative.
- Packaged shells use `HashRouter` automatically so routes work from one local document.

## Security settings

```js
contextIsolation: true
nodeIntegration: false
sandbox: true
webSecurity: true
```

External links open in the system browser.

## Appwrite / auth origin

The packaged app runs on `http://127.0.0.1:<port>`; Appwrite already accepts `localhost`/`127.0.0.1` origins, so no new platform is needed. Do **not** add `euno://app` — Appwrite returns `403 Invalid Scheme` for non-HTTP(S) origins. Local dev uses `http://127.0.0.1:5173`.

## Notes

- Windows builds are unsigned unless you add a signing certificate; local builds may show a SmartScreen warning.
- The installer is NSIS with a portable `.exe` alongside it.
- `release/` is gitignored.
