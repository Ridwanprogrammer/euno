# Image and media attribution

All fetched media is stored locally under `frontend/public/media/` and referenced through `content/media/manifest.json`. We do not hotlink third-party sites.

| Asset | Source | Author | Licence | Changes |
|---|---|---|---|---|
| `csc215-74ls00-nand.jpg` | [Wikimedia Commons — File:74LS00.jpg](https://commons.wikimedia.org/wiki/File:74LS00.jpg) | Mister rf | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) | Resized thumbnail only |
| `csc215-gate-symbols.svg` | Authored for Euno | Euno | Own work | — |

Mermaid's standalone browser build is vendored at `frontend/public/vendor/mermaid.min.js` from [jsDelivr](https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.min.js) (MIT licence). It is loaded lazily, only when a page contains a Mermaid diagram.
