const { contextBridge } = require('electron')

// Minimal, safe bridge. No Node APIs are exposed to the renderer.
contextBridge.exposeInMainWorld('eunoDesktop', {
  isDesktop: true,
  platform: process.platform,
})
