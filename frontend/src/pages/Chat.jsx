import { useState, useEffect, useRef, useMemo } from 'react'
import { useQuery } from '@tanstack/react-query'
import { useSearchParams, useNavigate, NavLink } from 'react-router-dom'
import { useAuth } from '../stores/authStore'
import {
  getCourses,
  getChatSessions,
  createChatSession,
  deleteChatSession,
  createChatMessage,
  requestAiReply,
} from '../lib/eunoData'
import { MarkdownRenderer } from '../components/MarkdownRenderer'
import {
  Bot, Sparkles, MessageSquare, X, Brain,
  Send, FileQuestion, Zap, Trash2, MoreHorizontal, Plus,
  Copy, Download, Clock, Paperclip, ArrowLeft, Menu,
} from 'lucide-react'

const PRESET_SUGGESTIONS = [
  {
    title: 'Practice questions',
    subtitle: 'Work through exam-style problems with solutions',
    icon: FileQuestion,
    iconBg: 'sf-suggest-icon--exam',
    prompt: 'Give me five exam-style practice questions for this course, then work through each solution step by step.',
  },
  {
    title: 'Explain from first principles',
    subtitle: 'Build intuition before the formal definitions',
    icon: Brain,
    iconBg: 'sf-suggest-icon--concept',
    prompt: 'Explain the core ideas of this subject from first principles using a simple analogy, then connect them to the formal definitions.',
  },
  {
    title: 'Revision sheet',
    subtitle: 'Key formulas, definitions and common mistakes',
    icon: Zap,
    iconBg: 'sf-suggest-icon--revision',
    prompt: 'Create a concise revision sheet with the key formulas, definitions, and the most common mistakes to avoid.',
  },
  {
    title: 'Quiz me',
    subtitle: 'Test your understanding as you go',
    icon: Sparkles,
    iconBg: 'sf-suggest-icon--quiz',
    prompt: 'Quiz me on this topic with five questions. Ask them one at a time and explain my answers.',
  },
]

export function Chat() {
  const [searchParams] = useSearchParams()
  const navigate = useNavigate()
  const { user } = useAuth()
  const [sessions, setSessions] = useState([])
  const [currentSessionId, setCurrentSessionId] = useState(null)
  const [input, setInput] = useState('')
  const [isLoading, setIsLoading] = useState(false)
  const [sidebarOpen, setSidebarOpen] = useState(() => window.innerWidth >= 900)
  const [selectedCourseCode, setSelectedCourseCode] = useState('ALL')
  const [selectedTopicId, setSelectedTopicId] = useState('ALL')
  const [attachments, setAttachments] = useState([])
  const [toast, setToast] = useState(null) // { type, message, timeoutId }

  const [contextMenuSessionId, setContextMenuSessionId] = useState(null)
  const [contextMenuPosition, setContextMenuPosition] = useState({ x: 0, y: 0 })
  const [confirmDeleteId, setConfirmDeleteId] = useState(null)
  const [quickToolsOpen, setQuickToolsOpen] = useState(false)

  const messagesEndRef = useRef(null)
  const fileInputRef = useRef(null)
  const textareaRef = useRef(null)
  const activeSessionRef = useRef(currentSessionId)
  const contextMenuRef = useRef(null)

  // Auto-grow textarea up to 4 lines
  useEffect(() => {
    const ta = textareaRef.current
    if (!ta) return
    ta.style.height = 'auto'
    ta.style.height = `${Math.min(ta.scrollHeight, 120)}px`
  }, [input])

  // Fetch courses list for context switching
  const { data: courses = [] } = useQuery({
    queryKey: ['courses'],
    queryFn: getCourses,
    staleTime: 5 * 60 * 1000,
  })

  const currentCourse = useMemo(() => {
    if (selectedCourseCode === 'ALL') return null
    return courses.find((c) => c.code === selectedCourseCode) || null
  }, [courses, selectedCourseCode])

  const courseTopics = currentCourse?.topics || []

  // Load chat sessions from backend
  useEffect(() => {
    async function loadSessions() {
      if (!user?.$id) return
      try {
        const list = await getChatSessions(user.$id)
        setSessions(list)
        if (list.length > 0 && !currentSessionId) {
          setCurrentSessionId(list[0].id)
        }
      } catch (err) {
        console.error('Failed to load sessions:', err)
      }
    }
    loadSessions()
  }, [user?.$id])

  // Handle URL prompt query parameter
  const initialPromptProcessed = useRef(false)
  useEffect(() => {
    const urlPrompt = searchParams.get('prompt')
    if (urlPrompt && !initialPromptProcessed.current) {
      initialPromptProcessed.current = true
      setInput(urlPrompt)
    }
  }, [searchParams])

  // Optional course/topic context from URL (e.g. AI Tutor handoff from Learn)
  useEffect(() => {
    const urlCourse = searchParams.get('course')
    if (urlCourse) setSelectedCourseCode(urlCourse.toUpperCase())
    const urlTopic = searchParams.get('topic')
    if (urlTopic) setSelectedTopicId(urlTopic)
  }, [searchParams])

  // Current session object and messages
  const currentSession = sessions.find((s) => s.id === currentSessionId)
  const messages = currentSession?.messages || []

  // Scroll to bottom when messages update
  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' })
  }, [messages.length, isLoading])

  // Close context menu when clicking outside (but not on the menu itself)
  useEffect(() => {
    const handleClickOutside = (e) => {
      if (contextMenuSessionId && contextMenuRef.current && !contextMenuRef.current.contains(e.target)) {
        setContextMenuSessionId(null)
        setConfirmDeleteId(null)
      }
    }
    document.addEventListener('mousedown', handleClickOutside)
    return () => document.removeEventListener('mousedown', handleClickOutside)
  }, [contextMenuSessionId])

  // Keep active session ref in sync
  useEffect(() => {
    activeSessionRef.current = currentSessionId
  }, [currentSessionId])

  // Toast helper
  const showToast = (type, message, duration = 3000) => {
    if (toast?.timeoutId) clearTimeout(toast.timeoutId)
    const timeoutId = setTimeout(() => setToast(null), duration)
    setToast({ type, message, timeoutId })
  }

  // Create a new chat session
  const handleNewChat = async () => {
    try {
      const title = selectedCourseCode !== 'ALL'
        ? `${selectedCourseCode} — New Chat`
        : 'New Chat'

      const payload = {
        title,
        course_id: currentCourse?.id || null,
        topic_id: selectedTopicId !== 'ALL' ? selectedTopicId : null,
      }

      const newSession = await createChatSession(user.$id, payload)
      setSessions((prev) => [newSession, ...prev])
      setCurrentSessionId(newSession.id)
      if (window.innerWidth < 900) setSidebarOpen(false)
    } catch (error) {
      console.error('Failed to create new session:', error)
    }
  }

  // Delete a chat session (two-step inline confirmation)
  const handleDeleteSession = async (sessionId) => {
    if (confirmDeleteId !== sessionId) {
      setConfirmDeleteId(sessionId)
      return
    }

    try {
      await deleteChatSession(sessionId)

      setSessions((prev) => prev.filter((s) => s.id !== sessionId))

      // If the deleted session was the active one, switch to another
      if (activeSessionRef.current === sessionId) {
        const remaining = sessions.filter((s) => s.id !== sessionId)
        const nextId = remaining.length > 0 ? remaining[0].id : null
        setCurrentSessionId(nextId)
        activeSessionRef.current = nextId
      }

      setContextMenuSessionId(null)
      setConfirmDeleteId(null)
      showToast('success', 'Conversation deleted.')
    } catch (error) {
      console.error('Failed to delete session:', error)
      setConfirmDeleteId(null)
      showToast('error', 'Could not delete. Please try again.')
    }
  }

  // Open context menu for session
  const openSessionContextMenu = (e, sessionId) => {
    e.preventDefault()
    e.stopPropagation()
    setContextMenuSessionId(sessionId)
    setContextMenuPosition({ x: e.clientX, y: e.clientY })
  }

  // Handle file uploads (image / text)
  const handleFileUpload = (e) => {
    const files = Array.from(e.target.files || [])
    if (!files.length) return

    files.forEach((file) => {
      const isImage = file.type.startsWith('image/')
      const reader = new FileReader()

      if (isImage) {
        reader.onload = (event) => {
          setAttachments((prev) => [
            ...prev,
            {
              kind: 'image',
              name: file.name,
              size: file.size,
              dataUrl: event.target.result,
            },
          ])
        }
      } else {
        reader.onload = (event) => {
          setAttachments((prev) => [
            ...prev,
            {
              kind: 'text',
              name: file.name,
              size: file.size,
              text: event.target.result,
            },
          ])
        }
      }
      reader.readAsDataURL(file)
    })

    if (fileInputRef.current) fileInputRef.current.value = ''
  }

  // Send message
  const handleSend = async (messageText) => {
    const content = (typeof messageText === 'string' ? messageText : input).trim()
    if ((!content && attachments.length === 0) || isLoading) return

    let activeSessionId = currentSessionId
    if (!activeSessionId) {
      try {
        const title = content.slice(0, 40) || 'New Chat'
        const newSession = await createChatSession(user.$id, {
          title,
          course_id: currentCourse?.id || null,
          topic_id: selectedTopicId !== 'ALL' ? selectedTopicId : null,
        })
        activeSessionId = newSession.id
        setSessions((prev) => [newSession, ...prev])
        setCurrentSessionId(activeSessionId)
        if (window.innerWidth < 900) setSidebarOpen(false)
      } catch (err) {
        console.error('Failed to create session:', err)
        return
      }
    }

    const currentAttachments = [...attachments]
    const userMsg = {
      role: 'user',
      content,
      attachments: currentAttachments,
      created_at: new Date().toISOString(),
    }

    // Optimistically update session
    setSessions((prev) =>
      prev.map((s) =>
        s.id === activeSessionId
          ? { ...s, messages: [...(s.messages || []), userMsg] }
          : s
      )
    )

    setInput('')
    setAttachments([])
    setIsLoading(true)

    try {
      await createChatMessage(user.$id, activeSessionId, {
        role: 'user',
        content,
        attachments: currentAttachments,
      })

      const reply = await requestAiReply(activeSessionId, content, selectedCourseCode)
      await createChatMessage(user.$id, activeSessionId, {
        role: 'assistant',
        content: reply.content,
        model_used: reply.model_used,
      })

      const assistantMsg = {
        role: 'assistant',
        content: reply.content,
        model_used: reply.model_used,
        created_at: new Date().toISOString(),
      }

      setSessions((prev) =>
        prev.map((s) =>
          s.id === activeSessionId
            ? { ...s, messages: [...(s.messages || []), assistantMsg] }
            : s
        )
      )
    } catch (error) {
      console.error('Failed to get response:', error)
      const errorMsg = {
        role: 'assistant',
        content: '**Could not reach the AI Tutor.** Please check your connection or try another prompt.',
        created_at: new Date().toISOString(),
      }
      setSessions((prev) =>
        prev.map((s) =>
          s.id === activeSessionId
            ? { ...s, messages: [...(s.messages || []), errorMsg] }
            : s
        )
      )
    } finally {
      setIsLoading(false)
    }
  }

  // Export current chat to Markdown
  const handleExportMarkdown = () => {
    if (!messages.length) return
    let md = `# Euno AI Tutor Session\n**Course:** ${selectedCourseCode}\n**Date:** ${new Date().toLocaleDateString()}\n\n---\n\n`
    messages.forEach((m) => {
      md += `### ${m.role === 'user' ? 'Student' : 'AI Tutor'}\n${m.content}\n\n`
    })
    const blob = new Blob([md], { type: 'text/markdown' })
    const url = URL.createObjectURL(blob)
    const a = document.createElement('a')
    a.href = url
    a.download = `euno-chat-${Date.now()}.md`
    a.click()
    URL.revokeObjectURL(url)
    showToast('success', 'Chat exported.')
  }

  const handleCopyMessage = (text) => {
    navigator.clipboard.writeText(text)
    showToast('success', 'Copied.')
  }

  // Get context display text
  const getContextDisplay = () => {
    if (selectedCourseCode === 'ALL') {
      return { title: '', subtitle: '' }
    }
    const courseName = currentCourse?.title || selectedCourseCode
    if (selectedTopicId !== 'ALL') {
      const topic = courseTopics.find((t) => (t.topic_id || t.id) === selectedTopicId)
      return { title: selectedCourseCode, subtitle: topic?.title || 'Topic' }
    }
    return { title: selectedCourseCode, subtitle: courseName }
  }

  const contextDisplay = getContextDisplay()

  // Compute chat title for the header
  const chatTitle = currentSession?.title ||
    (messages.length > 0 ? messages.find(m => m.role === 'user')?.content?.slice(0, 40) || '' : '') || 'New Chat'

  const formatTime = (iso) => {
    try {
      return new Date(iso).toLocaleTimeString([], { hour: 'numeric', minute: '2-digit' })
    } catch {
      return ''
    }
  }

  return (
    <div className="sf-app-body sf-chat-page">
      <div className={`sf-dashboard-layout ${sidebarOpen ? '' : 'sidebar-collapsed'}`}>
        {/* ─── Left Collapsible Sidebar ───────────────────────────────────── */}
        <aside
          className={`sf-chat-sidebar ${sidebarOpen ? 'is-open' : ''}`}
          id="gpt-sidebar"
          aria-label="Chat history and settings"
        >
          {/* Brand Logo */}
          <NavLink className="sf-chat-brand" to="/dashboard" onClick={() => setSidebarOpen(false)}>
            <img src="/icons/logo.png" alt="Euno Logo" className="sf-chat-brand-logo" />
            <span>Euno</span>
          </NavLink>

          {/* Scrollable area: conversations */}
          <div className="sf-chat-sidebar-scroll">
            {/* Recent Chats Section */}
            <div className="sf-chat-sidebar-section">
              <div className="sf-chat-sidebar-section-title">Recent Chats</div>
              <div className="sf-conversations-list" id="conversations-list">
                {sessions.length === 0 ? (
                  <div className="sf-empty-chats">
                    <Clock size={20} className="sf-chat-icon" aria-hidden="true" />
                    <p>Your saved chats will appear here.</p>
                  </div>
                ) : (
                  sessions.map((sess) => {
                    const isActive = sess.id === currentSessionId
                    const isContextMenuOpen = contextMenuSessionId === sess.id
                    const isGenericTitle = !sess.title || /^new chat$/i.test(sess.title)
                    const sessionDate = sess.created_at
                      ? isGenericTitle
                        ? formatTime(sess.created_at)
                        : new Date(sess.created_at).toLocaleDateString(undefined, { month: 'short', day: 'numeric' })
                      : ''
                    return (
                      <div
                        key={sess.id}
                        onClick={() => {
                          setCurrentSessionId(sess.id)
                          if (window.innerWidth < 1024) setSidebarOpen(false)
                        }}
                        onContextMenu={(e) => openSessionContextMenu(e, sess.id)}
                        className={`sf-conversation-item ${isActive ? 'is-active' : ''} ${isContextMenuOpen ? 'is-context-open' : ''}`}
                      >
                        <MessageSquare size={15} className={`sf-conversation-icon ${isActive ? 'is-active' : ''}`} />
                        <span className="sf-conversation-title">{sess.title || 'New chat'}</span>
                        {sessionDate && <span className="sf-conversation-date">{sessionDate}</span>}
                        <button
                          onClick={(e) => openSessionContextMenu(e, sess.id)}
                          className="sf-conversation-menu"
                          aria-label="Session options"
                        >
                          <MoreHorizontal size={14} className="sf-chat-icon" />
                        </button>
                        {/* Inline context menu (no portal — renders where clicked) */}
                        {isContextMenuOpen && (
                          <div
                            ref={contextMenuRef}
                            className="sf-session-context-menu"
                            style={{
                              left: Math.min(contextMenuPosition.x, window.innerWidth - 200),
                              top: Math.min(contextMenuPosition.y, window.innerHeight - 80),
                              position: 'fixed',
                              zIndex: 1000,
                            }}
                            onClick={(e) => e.stopPropagation()}
                          >
                            {confirmDeleteId === sess.id ? (
                              <>
                                <p className="sf-context-menu-warning">Delete this chat permanently?</p>
                                <button
                                  onClick={() => handleDeleteSession(sess.id)}
                                  className="sf-context-menu-item is-danger"
                                >
                                  <Trash2 size={14} />
                                  <span>Yes, delete</span>
                                </button>
                                <button
                                  onClick={() => setConfirmDeleteId(null)}
                                  className="sf-context-menu-item"
                                >
                                  <span>Cancel</span>
                                </button>
                              </>
                            ) : (
                              <button
                                onClick={() => handleDeleteSession(sess.id)}
                                className="sf-context-menu-item"
                              >
                                <Trash2 size={14} />
                                <span>Delete conversation</span>
                              </button>
                            )}
                          </div>
                        )}
                      </div>
                    )
                  })
                )}
              </div>
              {sessions.length > 0 && (
                <div className="sf-chat-scroll-hint" aria-hidden="true">
                  see more
                </div>
              )}
            </div>
          </div>

          {/* Sidebar User Info */}
          <div className="sf-chat-sidebar-user">
            <div className="sf-chat-avatar">
              {user?.full_name?.charAt(0).toUpperCase() || user?.username?.charAt(0).toUpperCase() || 'U'}
            </div>
            <div className="sf-chat-user-info">
              <div className="sf-chat-user-name">{user?.isAdmin ? 'White Dragon' : user?.full_name || user?.username || 'Student'}</div>
              <div className="sf-chat-user-school">Federal University, Gusau</div>
            </div>
          </div>
        </aside>

        {sidebarOpen && (
          <button
            type="button"
            className="sf-chat-sidebar-backdrop"
            aria-label="Close chat history"
            onClick={() => setSidebarOpen(false)}
          />
        )}

        {/* ─── Main Chat Stage ────────────────────────────────────────────────── */}
        <div className="sf-chat-stage">
          {/* Euno chat header */}
          <header className="sf-chat-header">
            <div className="sf-chat-header-left">
              <button
                onClick={() => setSidebarOpen((open) => !open)}
                className="sf-chat-btn-menu"
                id="sidebar-open-btn"
                title={sidebarOpen ? 'Close chat history' : 'Open chat history'}
                aria-label={sidebarOpen ? 'Close chat history' : 'Open chat history'}
                aria-expanded={sidebarOpen}
                aria-controls="gpt-sidebar"
              >
                <Menu size={18} className="sf-chat-icon" />
              </button>

              <button
                type="button"
                className="sf-chat-btn-menu"
                title="Go back"
                aria-label="Go back"
                onClick={() => {
                  const historyIndex = window.history.state?.idx
                  navigate(Number.isInteger(historyIndex) && historyIndex > 0 ? -1 : '/dashboard')
                }}
              >
                <ArrowLeft size={18} className="sf-chat-icon" />
              </button>

              <div className="sf-chat-title-display">
                <span className="sf-chat-title-text">{chatTitle}</span>
                {contextDisplay.title && (
                  <span className="sf-chat-title-context">{contextDisplay.title}</span>
                )}
              </div>
            </div>

            <div className="sf-chat-header-right">
              <button
                onClick={handleExportMarkdown}
                className="sf-chat-btn-export"
                title="Export chat to Markdown"
                aria-label="Export chat"
                disabled={!messages.length || isLoading}
              >
                <Download size={16} className="sf-chat-icon" />
                <span>Export</span>
              </button>
              <button
                onClick={handleNewChat}
                className="sf-chat-btn-new-chat"
                title="Start a new chat"
                aria-label="New chat"
              >
                <Plus size={15} className="sf-chat-icon" />
                <span>New chat</span>
              </button>
            </div>
          </header>

          {/* Messages Container */}
          <div className="sf-chat-messages" id="messages-container">
            <div className="sf-chat-messages-inner" id="messages-inner">
              {messages.length === 0 ? (
                /* Empty State Hero & Suggestion Cards */
                <div className="sf-chat-empty">
                  <div className="sf-chat-empty-greeting">
                    <h1 className="sf-chat-empty-title">
                      {selectedCourseCode === 'ALL'
                        ? 'Where should we start?'
                        : `Work through ${selectedCourseCode}`}
                    </h1>
                    <p className="sf-chat-empty-sub">
                      Your AI Tutor uses your study notes. Ask a question or choose a task below.
                    </p>
                  </div>

                  {/* Suggested study prompts */}
                  <div className="sf-chat-suggestions">
                    {PRESET_SUGGESTIONS.map((suggestion, idx) => (
                      <button
                        key={idx}
                        type="button"
                        className="sf-suggestion-card"
                        onClick={() => handleSend(suggestion.prompt)}
                        disabled={isLoading}
                      >
                        <div className={`sf-suggestion-icon ${suggestion.iconBg}`} aria-hidden="true">
                          <suggestion.icon size={22} />
                        </div>
                        <div className="sf-suggestion-text">
                          <span className="sf-suggestion-title">{suggestion.title}</span>
                          <span className="sf-suggestion-sub">{suggestion.subtitle}</span>
                        </div>
                      </button>
                    ))}
                  </div>

                </div>
              ) : (
                /* Message List */
                <div className="sf-chat-message-list">
                  {messages.map((msg, idx) => (
                    <div
                      key={idx}
                      className={`sf-chat-message ${msg.role === 'user' ? 'sf-msg-user' : 'sf-msg-assistant'}`}
                    >
                      {msg.role === 'assistant' && (
                        <div className="sf-msg-avatar">
                          <img src="/icons/logo.png" alt="" />
                        </div>
                      )}
                      <div className="sf-msg-bubble">
                        <MarkdownRenderer content={msg.content} />
                        {msg.role === 'assistant' && (
                          <div className="sf-msg-actions">
                            <button
                              type="button"
                              className="sf-msg-btn-copy"
                              onClick={() => handleCopyMessage(msg.content)}
                              aria-label="Copy message"
                              title="Copy"
                            >
                              <Copy size={14} className="sf-chat-icon" />
                            </button>
                          </div>
                        )}
                      </div>
                      <div className="sf-msg-meta">
                        <span className="sf-msg-role">{msg.role === 'user' ? 'You' : 'AI Tutor'}</span>
                        <span className="sf-msg-time">{formatTime(msg.created_at)}</span>
                      </div>
                    </div>
                  ))}
                  {isLoading && (
                    <div className="sf-chat-message sf-msg-assistant sf-msg-loading">
                      <div className="sf-msg-avatar">
                        <img src="/icons/logo.png" alt="" />
                      </div>
                      <div className="sf-msg-bubble">
                        <div className="sf-thinking">
                          <span /><span /><span />
                        </div>
                      </div>
                    </div>
                  )}
                  <span ref={messagesEndRef} />
                </div>
              )}
            </div>
          </div>

          {/* Input Composer */}
          <div className="sf-chat-input-dock">
            <div className="sf-chat-input-wrapper">
              {/* Quick Prompt Pills Bar */}
              {messages.length > 0 && (
                <div
                  className="sf-chat-quick-chips"
                  id="sf-chat-quick-chips"
                  role="group"
                  aria-label="Suggested follow-up prompts; scroll horizontally for more"
                >
                  <button
                    type="button"
                    className="sf-chat-quick-chip"
                    onClick={() => handleSend('Generate 5 exam practice questions for this subject.')}
                    disabled={isLoading}
                  >
                    <span>Practice questions</span>
                  </button>
                  <button
                    type="button"
                    className="sf-chat-quick-chip"
                    onClick={() => handleSend('Explain this concept step-by-step from first principles.')}
                    disabled={isLoading}
                  >
                    <span>Explain simply</span>
                  </button>
                  <button
                    type="button"
                    className="sf-chat-quick-chip"
                    onClick={() => handleSend('Create 5 question-answer flashcard pairs for quick revision.')}
                    disabled={isLoading}
                  >
                    <span>Flashcards</span>
                  </button>
                  <button
                    type="button"
                    className="sf-chat-quick-chip"
                    onClick={() => handleSend('List all key mathematical formulas and definitions for this topic.')}
                    disabled={isLoading}
                  >
                    <span>Formula sheet</span>
                  </button>
                  <button
                    type="button"
                    className="sf-chat-quick-chip"
                    onClick={() => handleSend('Give me a Nigerian real-world application of this concept.')}
                    disabled={isLoading}
                  >
                    <span>Real-world example</span>
                  </button>
                </div>
              )}

              <div className="sf-chat-capsule" id="input-capsule">
                {/* Quick tool prompt button */}
                <button
                  className="sf-chat-tool-btn"
                  id="capsule-tool-btn"
                  title="Quick actions & file upload"
                  aria-label="Quick actions"
                  aria-expanded={quickToolsOpen}
                  aria-controls="quick-tools-menu"
                  onClick={() => setQuickToolsOpen((v) => !v)}
                >
                  <Plus size={18} className="sf-chat-icon" />
                </button>
                <input
                  type="file"
                  id="chat-file-input"
                  ref={fileInputRef}
                  onChange={handleFileUpload}
                  accept="image/*,.pdf,.txt,.md,.json"
                  style={{ display: 'none' }}
                  disabled={isLoading}
                />

                <textarea
                  ref={textareaRef}
                  id="gpt-chat-textarea"
                  value={input}
                  onChange={(e) => setInput(e.target.value)}
                  onKeyDown={(e) => {
                    if (e.key === 'Enter' && !e.shiftKey) {
                      e.preventDefault()
                      handleSend()
                    }
                  }}
                  placeholder={isLoading ? 'AI Tutor is thinking…' : 'Ask a question, paste notes, or work through an exam problem…'}
                  rows={1}
                  className="sf-chat-textarea"
                  disabled={isLoading}
                  aria-label="Chat input"
                  spellCheck={false}
                />

                {/* Morphing Circular Send / Stop Button */}
                <button
                  type="button"
                  onClick={() => handleSend()}
                  className="sf-chat-send-btn"
                  disabled={isLoading || (!input.trim() && attachments.length === 0)}
                  aria-label="Send message"
                >
                  <Send size={20} className="sf-chat-icon" />
                </button>
              </div>

              <div className={`sf-chat-attachment-tray ${attachments.length > 0 ? 'is-visible' : ''}`} id="attachment-tray">
                {attachments.map((att, idx) => (
                  <div key={idx} className="sf-chat-attachment-chip">
                    <span>{att.name}</span>
                    <button
                      type="button"
                      onClick={() => setAttachments((prev) => prev.filter((_, i) => i !== idx))}
                      className="sf-chat-attachment-remove"
                      aria-label="Remove attachment"
                    >
                      <X size={12} className="sf-chat-icon" />
                    </button>
                  </div>
                ))}
              </div>
              <div className={`sf-chat-quick-tools ${quickToolsOpen ? 'is-open' : ''}`} id="quick-tools-menu">
                <button
                  type="button"
                  className="sf-chat-quick-tool"
                  onClick={() => {
                    setQuickToolsOpen(false)
                    fileInputRef.current?.click()
                  }}
                >
                  <Paperclip size={14} className="sf-chat-icon" />
                  <span>Attach image or note file</span>
                </button>
                <button
                  type="button"
                  className="sf-chat-quick-tool"
                  onClick={() => {
                    setQuickToolsOpen(false)
                    handleSend('Explain this topic with a simple example, then give me a short practice task.')
                  }}
                >
                  <Sparkles size={14} className="sf-chat-icon" />
                  <span>Explain + practice</span>
                </button>
                <button
                  type="button"
                  className="sf-chat-quick-tool"
                  onClick={() => {
                    setQuickToolsOpen(false)
                    handleSend('Quiz me with 5 exam-style questions. Hide the answers until after the questions.')
                  }}
                >
                  <Bot size={14} className="sf-chat-icon" />
                  <span>Quiz me</span>
                </button>
                <button
                  type="button"
                  className="sf-chat-quick-tool"
                  onClick={() => {
                    setQuickToolsOpen(false)
                    handleSend('Turn this into concise flashcards with question and answer pairs.')
                  }}
                >
                  <FileQuestion size={14} className="sf-chat-icon" />
                  <span>Make flashcards</span>
                </button>
                <button
                  type="button"
                  className="sf-chat-quick-tool"
                  onClick={() => {
                    setQuickToolsOpen(false)
                    handleSend('Summarize the key points and list common exam traps.')
                  }}
                >
                  <Zap size={14} className="sf-chat-icon" />
                  <span>Summarize</span>
                </button>
              </div>

              <div className="sf-chat-disclaimer">
                AI Tutor works from your Euno notes. Check important formulas against your course material.
              </div>
            </div>
          </div>
        </div>
      </div>

      {toast && (
        <div className="sf-toast sf-toast--show" role="status" aria-live="polite">
          <span className="sf-toast-message">{toast.message}</span>
        </div>
      )}
    </div>
  )
}

export default Chat