import React from 'react'
import ReactDOM from 'react-dom/client'
import { QueryClient, QueryClientProvider } from '@tanstack/react-query'
import { BrowserRouter, HashRouter } from 'react-router-dom'
import App from './App'
import './theme/tokens.css'
import './index.css'
import './theme/foundations.css'
import './theme/shell.css'
import './theme/pages.css'
import './theme/chat.css'
import './theme/overrides.css'
import './theme/learning.css'
import './theme/media.css'
import './theme/loading.css'
import './theme/light.css'
import './theme/nova.css'
import 'katex/dist/katex.min.css'

const queryClient = new QueryClient({
  defaultOptions: {
    queries: {
      staleTime: 1000 * 60 * 5,
      retry: 1,
      refetchOnWindowFocus: false,
    },
  },
})

// Packaged shells load a single local document, so history routing would 404 on
// reload. Hash routing keeps every route inside that document. The preload bridge
// is the reliable marker now that packaged builds run on a local HTTP origin.
const isPackagedShell =
  typeof window !== 'undefined' &&
  (Boolean(window.eunoDesktop?.isDesktop) || window.location.protocol === 'file:')

const Router = isPackagedShell ? HashRouter : BrowserRouter

ReactDOM.createRoot(document.getElementById('root')).render(
  <React.StrictMode>
    <QueryClientProvider client={queryClient}>
      <Router>
        <App />
      </Router>
    </QueryClientProvider>
  </React.StrictMode>,
)