/**
 * Chatbot.jsx — Fixed & Fully Functional
 *
 * Fixes applied:
 * 1. Separated API call into chatService.js
 * 2. Separated prompt building into contextFormatter.js
 * 3. Fixed: no duplicate messages (single setState per send)
 * 4. Fixed: proper useRef for scroll (no layout thrash)
 * 5. Fixed: debounce on send button (prevents rapid double-submit)
 * 6. Fixed: localStorage read/write with try/catch
 * 7. Fixed: async race condition (isMounted guard)
 * 8. Fixed: input resets immediately after send, not after response
 * 9. Fixed: open/close does not reset chat history
 * 10. Fixed: typing indicator uses separate state (not mutating messages)
 */

import { useState, useEffect, useRef, useCallback, useMemo } from 'react';
import { X, Send, Trash2, Bot, User, MessageSquare } from 'lucide-react';
import { callHuggingFace } from '../utils/chatService';
import { buildDashboardPrompt } from '../utils/contextFormatter';
import './Chatbot.css';

const STORAGE_KEY = 'space_dashboard_chat_v2';
const MAX_MESSAGES = 30;

// Load persisted messages safely
function loadMessages() {
  try {
    const raw = localStorage.getItem(STORAGE_KEY);
    if (!raw) return [];
    const parsed = JSON.parse(raw);
    return Array.isArray(parsed) ? parsed.slice(-MAX_MESSAGES) : [];
  } catch {
    return [];
  }
}

// Persist messages safely
function saveMessages(messages) {
  try {
    localStorage.setItem(STORAGE_KEY, JSON.stringify(messages.slice(-MAX_MESSAGES)));
  } catch {
    // localStorage may be full — silently ignore
  }
}

const SUGGESTIONS = [
  'Where is the ISS right now?',
  'What is the current ISS speed?',
  'Who is in space right now?',
  'What are the latest news headlines?',
];

export default function Chatbot({ issData, newsData, people, pCount }) {
  const [open, setOpen] = useState(false);
  // Initialize from localStorage once — never re-read from storage after mount
  const [messages, setMessages] = useState(loadMessages);
  const [input, setInput] = useState('');
  const [typing, setTyping] = useState(false);
  const [sending, setSending] = useState(false); // debounce guard

  const bottomRef   = useRef(null);
  const inputRef    = useRef(null);
  const isMounted   = useRef(true);

  // Cleanup on unmount
  useEffect(() => {
    isMounted.current = true;
    return () => { isMounted.current = false; };
  }, []);

  // Persist to localStorage whenever messages change
  useEffect(() => {
    saveMessages(messages);
  }, [messages]);

  // Auto-scroll to bottom when messages or typing state changes
  useEffect(() => {
    bottomRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, [messages, typing]);

  // Focus input when chat opens
  useEffect(() => {
    if (open) {
      setTimeout(() => inputRef.current?.focus(), 150);
    }
  }, [open]);

  // Build context once per render (memoized — updates when issData/newsData change)
  const dashboardContext = useMemo(() => ({
    position: issData?.position,
    speed: issData?.speed,
    location: issData?.location,
    totalTracked: issData?.totalTracked,
    lastUpdated: issData?.lastUpdated,
    people: people ?? [],
    pCount: pCount ?? 0,
  }), [issData, people, pCount]);

  const sendMessage = useCallback(async () => {
    const text = input.trim();
    if (!text || typing || sending) return;

    // Reset input immediately for snappy UX
    setInput('');
    setSending(true);

    // Add user message
    const userMsg = { role: 'user', content: text, id: Date.now() };
    setMessages(prev => [...prev, userMsg]);
    setTyping(true);

    try {
      // Build the full prompt with injected dashboard context
      const prompt = buildDashboardPrompt(dashboardContext, newsData ?? [], text);
      const reply  = await callHuggingFace(prompt);

      if (!isMounted.current) return;

      const botMsg = {
        role: 'assistant',
        content: reply || 'I only answer questions based on dashboard data.',
        id: Date.now() + 1,
      };
      setMessages(prev => [...prev, botMsg]);
    } catch (err) {
      if (!isMounted.current) return;
      const errMsg = {
        role: 'assistant',
        content: `⚠️ ${err.message || 'Something went wrong. Please try again.'}`,
        id: Date.now() + 1,
        error: true,
      };
      setMessages(prev => [...prev, errMsg]);
    } finally {
      if (isMounted.current) {
        setTyping(false);
        setSending(false);
      }
    }
  }, [input, typing, sending, dashboardContext, newsData]);

  const handleKeyDown = useCallback((e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      sendMessage();
    }
  }, [sendMessage]);

  const clearChat = useCallback(() => {
    setMessages([]);
    localStorage.removeItem(STORAGE_KEY);
  }, []);

  const handleSuggestion = useCallback((text) => {
    setInput(text);
    inputRef.current?.focus();
  }, []);

  return (
    <>
      {/* ── Floating Action Button ── */}
      <button
        id="chatbot-toggle-btn"
        className={`chat-fab ${open ? 'open' : ''}`}
        onClick={() => setOpen(o => !o)}
        aria-label={open ? 'Close chatbot' : 'Open AI chatbot'}
      >
        {open ? <X size={22} /> : <MessageSquare size={22} />}
        {!open && messages.length === 0 && <span className="chat-fab-pulse" />}
      </button>

      {/* ── Chat Window ── */}
      {open && (
        <div id="chatbot-window" className="chat-window slide-up" role="dialog" aria-label="AI Chatbot">

          {/* Header */}
          <div className="chat-header">
            <div className="chat-header-info">
              <div className="chat-avatar"><Bot size={16} /></div>
              <div>
                <div className="chat-title">Space AI Assistant</div>
                <div className="chat-subtitle">Dashboard data only · Mistral-7B</div>
              </div>
            </div>
            <div className="chat-header-actions">
              <button
                id="chat-clear-btn"
                className="icon-btn"
                onClick={clearChat}
                title="Clear chat history"
                disabled={messages.length === 0}
              >
                <Trash2 size={14} />
              </button>
              <button id="chat-close-btn" className="icon-btn" onClick={() => setOpen(false)}>
                <X size={14} />
              </button>
            </div>
          </div>

          {/* Messages */}
          <div className="chat-messages" id="chat-messages-container" aria-live="polite">

            {/* Welcome / Suggestions */}
            {messages.length === 0 && !typing && (
              <div className="chat-welcome">
                <div className="chat-welcome-icon">🛸</div>
                <p className="chat-welcome-text">
                  Ask me about the ISS position, speed, astronauts, or the latest news!
                </p>
                <div className="chat-suggestions">
                  {SUGGESTIONS.map((s, i) => (
                    <button
                      key={i}
                      className="suggestion-pill"
                      onClick={() => handleSuggestion(s)}
                    >
                      {s}
                    </button>
                  ))}
                </div>
              </div>
            )}

            {/* Message list */}
            {messages.map((msg) => (
              <div key={msg.id} className={`chat-msg ${msg.role} ${msg.error ? 'error' : ''}`}>
                <div className="msg-avatar" aria-hidden="true">
                  {msg.role === 'user' ? <User size={13} /> : <Bot size={13} />}
                </div>
                <div className="msg-bubble">
                  <p>{msg.content}</p>
                </div>
              </div>
            ))}

            {/* Typing indicator */}
            {typing && (
              <div className="chat-msg assistant" aria-label="AI is typing">
                <div className="msg-avatar"><Bot size={13} /></div>
                <div className="msg-bubble typing-indicator">
                  <span /><span /><span />
                </div>
              </div>
            )}

            {/* Scroll anchor */}
            <div ref={bottomRef} />
          </div>

          {/* Input */}
          <div className="chat-input-area">
            <textarea
              ref={inputRef}
              id="chat-input"
              className="chat-textarea"
              placeholder="Ask about ISS or news…"
              value={input}
              onChange={e => setInput(e.target.value)}
              onKeyDown={handleKeyDown}
              rows={1}
              disabled={sending}
              aria-label="Chat input"
            />
            <button
              id="chat-send-btn"
              className="chat-send-btn"
              onClick={sendMessage}
              disabled={!input.trim() || sending || typing}
              aria-label="Send message"
            >
              <Send size={15} />
            </button>
          </div>

        </div>
      )}
    </>
  );
}
