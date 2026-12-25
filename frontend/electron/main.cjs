const { app, BrowserWindow, shell } = require('electron')
const http = require('http')
const fs = require('fs')
const path = require('path')

const DIST_DIR = path.join(__dirname, '..', 'dist')
const DEV_URL = process.env.ELECTRON_START_URL

const MIME_TYPES = {
  '.html': 'text/html; charset=utf-8',
  '.js': 'text/javascript; charset=utf-8',
  '.mjs': 'text/javascript; charset=utf-8',
  '.css': 'text/css; charset=utf-8',
  '.json': 'application/json; charset=utf-8',
  '.map': 'application/json; charset=utf-8',
  '.svg': 'image/svg+xml',
  '.png': 'image/png',
  '.jpg': 'image/jpeg',
  '.jpeg': 'image/jpeg',
  '.gif': 'image/gif',
  '.webp': 'image/webp',
  '.ico': 'image/x-icon',
  '.woff': 'font/woff',
  '.woff2': 'font/woff2',
  '.ttf': 'font/ttf',
  '.otf': 'font/otf',
  '.txt': 'text/plain; charset=utf-8',
}

let mainWindow
let staticServer

/**
 * Appwrite rejects requests from unknown origins, including custom schemes such
 * as euno:// ("Invalid Scheme ... not supported"). Serving dist/ from a local
 * HTTP origin keeps every API call on an origin already registered in Appwrite
 * (127.0.0.1), with real CORS headers and working auth cookies.
 */
function startStaticServer() {
  return new Promise((resolve, reject) => {
    const server = http.createServer((request, response) => {
      let pathname
      try {
        pathname = decodeURIComponent(new URL(request.url, 'http://127.0.0.1').pathname)
      } catch {
        response.writeHead(400).end('Bad request')
        return
      }

      const target = path.join(DIST_DIR, pathname.replace(/^\/+/, '') || 'index.html')
      const insideDist = target === DIST_DIR || target.startsWith(DIST_DIR + path.sep)
      if (!insideDist) {
        response.writeHead(403).end('Forbidden')
        return
      }

      fs.readFile(target, (error, contents) => {
        if (error) {
          // HashRouter keeps routes inside index.html, but fall back for safety.
          fs.readFile(path.join(DIST_DIR, 'index.html'), (indexError, indexHtml) => {
            if (indexError) {
              response.writeHead(404).end('Not found')
              return
            }
            response.writeHead(200, {
              'Content-Type': MIME_TYPES['.html'],
              'Cache-Control': 'no-cache',
            })
            response.end(indexHtml)
          })
          return
        }

        response.writeHead(200, {
          'Content-Type': MIME_TYPES[path.extname(target).toLowerCase()] || 'application/octet-stream',
          'Cache-Control': 'no-cache',
        })
        response.end(contents)
      })
    })

    server.on('error', reject)
    // Port 0 asks the OS for a free port, so multiple builds/users never clash.
    server.listen(0, '127.0.0.1', () => resolve(server))
  })
}

function createWindow(appUrl) {
  mainWindow = new BrowserWindow({
    width: 1440,
    height: 900,
    minWidth: 960,
    minHeight: 640,
    backgroundColor: '#071018',
    title: 'Euno',
    webPreferences: {
      preload: path.join(__dirname, 'preload.cjs'),
      contextIsolation: true,
      nodeIntegration: false,
      sandbox: true,
      webSecurity: true,
    },
  })

  mainWindow.setMenuBarVisibility(false)
  mainWindow.loadURL(appUrl)

  // Keep external links in the system browser, not inside the app window.
  mainWindow.webContents.setWindowOpenHandler(({ url }) => {
    if (/^https?:/i.test(url)) shell.openExternal(url)
    return { action: 'deny' }
  })

  mainWindow.on('closed', () => {
    mainWindow = null
  })
}

const gotLock = app.requestSingleInstanceLock()

if (!gotLock) {
  app.quit()
} else {
  app.on('second-instance', () => {
    if (mainWindow) {
      if (mainWindow.isMinimized()) mainWindow.restore()
      mainWindow.focus()
    }
  })

  app.whenReady().then(async () => {
    let appUrl = DEV_URL
    if (!appUrl) {
      staticServer = await startStaticServer()
      appUrl = `http://127.0.0.1:${staticServer.address().port}/index.html`
    }
    createWindow(appUrl)

    app.on('activate', () => {
      if (BrowserWindow.getAllWindows().length === 0) createWindow(appUrl)
    })
  })

  app.on('window-all-closed', () => {
    if (staticServer) staticServer.close()
    staticServer = null
    if (process.platform !== 'darwin') app.quit()
  })
}
