const { app, BrowserWindow, shell, protocol, net } = require('electron')
const path = require('path')
const { pathToFileURL } = require('url')

const DIST_DIR = path.join(__dirname, '..', 'dist')
const DEV_URL = process.env.ELECTRON_START_URL

// A custom secure scheme gives the packaged app a stable origin for Appwrite.
protocol.registerSchemesAsPrivileged([
  {
    scheme: 'euno',
    privileges: {
      standard: true,
      secure: true,
      supportFetchAPI: true,
      corsEnabled: true,
      stream: true,
    },
  },
])

let mainWindow

function registerAppProtocol() {
  protocol.handle('euno', (request) => {
    const url = new URL(request.url)
    let pathname = decodeURIComponent(url.pathname || '/')
    if (pathname === '/' || pathname === '') pathname = '/index.html'

    const target = path.join(DIST_DIR, pathname)
    const insideDist = target === DIST_DIR || target.startsWith(DIST_DIR + path.sep)
    if (!insideDist) return new Response('Forbidden', { status: 403 })

    return net.fetch(pathToFileURL(target).toString())
  })
}

function createWindow() {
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

  if (DEV_URL) {
    mainWindow.loadURL(DEV_URL)
  } else {
    mainWindow.loadURL('euno://app/index.html')
  }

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

  app.whenReady().then(() => {
    registerAppProtocol()
    createWindow()

    app.on('activate', () => {
      if (BrowserWindow.getAllWindows().length === 0) createWindow()
    })
  })

  app.on('window-all-closed', () => {
    if (process.platform !== 'darwin') app.quit()
  })
}
