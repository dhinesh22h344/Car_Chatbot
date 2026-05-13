import { useState, useEffect, useRef } from 'react'
import { sendMessage, getSuggestions } from '../api'
import ReplyText from '../components/ReplyText'
import logo from '../assets/logo.png'

// ── Typing indicator ──────────────────────────────────────────────────────────
function TypingDots() {
  return (
    <div className="flex items-center gap-1 px-4 py-3">
      {[0, 1, 2].map((i) => (
        <span
          key={i}
          className="dot w-2 h-2 bg-gray-500 rounded-full inline-block"
        />
      ))}
    </div>
  )
}

// ── Intent badge colours ──────────────────────────────────────────────────────
const INTENT_STYLE = {
  car_lookup:       'bg-blue-900/60 text-blue-300 border-blue-700',
  name_lookup:      'bg-blue-900/60 text-blue-300 border-blue-700',
  issue_diagnosis:  'bg-red-900/60 text-red-300 border-red-700',
  warning_light:    'bg-orange-900/60 text-orange-300 border-orange-700',
  maintenance_help: 'bg-green-900/60 text-green-300 border-green-700',
  mileage_help:     'bg-yellow-900/60 text-yellow-300 border-yellow-700',
  insurance_help:   'bg-purple-900/60 text-purple-300 border-purple-700',
  greeting:         'bg-gray-800 text-gray-400 border-gray-700',
}

const INTENT_LABEL = {
  car_lookup:       '🔍 Car Lookup',
  name_lookup:      '🔍 Car Lookup',
  issue_diagnosis:  '🔧 Issue Diagnosis',
  warning_light:    '💡 Warning Light',
  maintenance_help: '🛠 Maintenance',
  mileage_help:     '⛽ Mileage Tips',
  insurance_help:   '📋 Insurance',
  greeting:         '👋 Greeting',
}

// ── Message bubble ────────────────────────────────────────────────────────────
function Message({ msg }) {
  const isUser = msg.role === 'user'

  if (isUser) {
    return (
      <div className="msg-enter flex justify-end">
        <div className="max-w-[75%] bg-blue-600 text-white px-4 py-2.5 rounded-2xl rounded-tr-sm text-sm">
          {msg.text}
        </div>
      </div>
    )
  }

  return (
    <div className="msg-enter flex gap-3">
      {/* Bot avatar */}
      <div className="w-8 h-8 rounded-full overflow-hidden flex-shrink-0 shadow">
        <img src={logo} alt="Car Assistant AI" className="w-full h-full object-cover" />
      </div>

      <div className="max-w-[82%] space-y-2">
        {/* Intent badge */}
        {msg.intent && INTENT_LABEL[msg.intent] && (
          <span className={`inline-block text-xs px-2 py-0.5 rounded-full border font-medium ${INTENT_STYLE[msg.intent] || 'bg-gray-800 text-gray-400 border-gray-700'}`}>
            {INTENT_LABEL[msg.intent]}
          </span>
        )}

        {/* Reply bubble */}
        <div className="bg-gray-800 border border-gray-700 text-gray-100 px-4 py-3 rounded-2xl rounded-tl-sm text-sm">
          <ReplyText text={msg.text} />
        </div>

        {/* Car data card (when car_lookup / name_lookup returns a single car) */}
        {(msg.intent === 'car_lookup' || msg.intent === 'name_lookup') && msg.data && !Array.isArray(msg.data) && (
          <div className="bg-gray-900 border border-blue-800 rounded-xl p-4 text-sm space-y-2">
            <div className="grid grid-cols-2 gap-x-4 gap-y-1.5">
              {[
                ['Registration', msg.data.car_number],
                ['Owner', msg.data.owner_name],
                ['Vehicle', `${msg.data.brand} ${msg.data.model_name}`],
                ['Fuel', msg.data.fuel_type],
                ['Year', msg.data.registration_year],
                ['Insurance', msg.data.insurance_expiry || 'N/A'],
                ['PUC Expiry', msg.data.pollution_expiry || 'N/A'],
              ].map(([k, v]) => (
                <div key={k}>
                  <span className="text-gray-500 text-xs">{k}</span>
                  <p className="text-white font-medium capitalize">{v}</p>
                </div>
              ))}
            </div>
          </div>
        )}
      </div>
    </div>
  )
}

// ── Main Chat page ────────────────────────────────────────────────────────────
const WELCOME = {
  id: 0,
  role: 'bot',
  intent: 'greeting',
  text: "👋 **Hello! I'm Car Assistant AI.**\n\nI can help you with:\n🔍 **Car Lookup** — Type any car number (e.g. *TN09AB1234*)\n🔧 **Problem Diagnosis** — Describe what's wrong with your car\n💡 **Warning Lights** — Ask what a dashboard light means\n🛠️ **Maintenance Tips** — Oil, tyres, battery, and more\n⛽ **Mileage Tips** — How to save fuel\n📋 **Insurance & Documents** — PUC, policy info\n\nWhat can I help you with today?",
}

export default function Chat() {
  const [messages, setMessages] = useState([WELCOME])
  const [input, setInput] = useState('')
  const [loading, setLoading] = useState(false)
  const [suggestions, setSuggestions] = useState([])
  const [listening, setListening] = useState(false)
  const bottomRef = useRef(null)
  const inputRef = useRef(null)

  useEffect(() => {
    getSuggestions()
      .then((r) => setSuggestions(r.data.suggestions || []))
      .catch(() => {})
  }, [])

  useEffect(() => {
    bottomRef.current?.scrollIntoView({ behavior: 'smooth' })
  }, [messages, loading])

  const send = async (text) => {
    const msg = text.trim()
    if (!msg || loading) return

    setMessages((prev) => [...prev, { id: Date.now(), role: 'user', text: msg }])
    setInput('')
    setLoading(true)

    try {
      const { data } = await sendMessage(msg)
      setMessages((prev) => [
        ...prev,
        {
          id: Date.now() + 1,
          role: 'bot',
          text: data.reply,
          intent: data.intent,
          data: data.data,
        },
      ])
    } catch {
      setMessages((prev) => [
        ...prev,
        {
          id: Date.now() + 1,
          role: 'bot',
          intent: null,
          text: "Sorry, I couldn't reach the server. Please try again.",
        },
      ])
    } finally {
      setLoading(false)
      inputRef.current?.focus()
    }
  }

  // ── Voice input ─────────────────────────────────────────────────────────────
  const startVoice = () => {
    const SR = window.SpeechRecognition || window.webkitSpeechRecognition
    if (!SR) { alert('Voice input not supported in this browser.'); return }
    const r = new SR()
    r.lang = 'en-IN'
    r.onstart = () => setListening(true)
    r.onend = () => setListening(false)
    r.onresult = (e) => {
      const t = e.results[0][0].transcript
      setInput(t)
      send(t)
    }
    r.start()
  }

  const clearChat = () => setMessages([WELCOME])

  const showSuggestions = messages.length <= 2

  return (
    <div className="flex flex-col h-[calc(100vh-56px)] bg-gray-950">
      {/* Header bar */}
      <div className="bg-gray-900 border-b border-gray-800 px-4 py-2.5 flex items-center justify-between">
        <div className="flex items-center gap-2">
          <span className="w-2 h-2 bg-green-400 rounded-full animate-pulse" />
          <span className="text-white font-semibold text-sm">Car Assistant AI</span>
          <span className="text-gray-500 text-xs">• Automotive Expert</span>
        </div>
        <button
          onClick={clearChat}
          className="text-gray-500 hover:text-white text-xs transition-colors"
        >
          Clear chat
        </button>
      </div>

      {/* Messages */}
      <div className="flex-1 overflow-y-auto px-4 py-4 space-y-4">
        {messages.map((msg) => (
          <Message key={msg.id} msg={msg} />
        ))}

        {loading && (
          <div className="flex gap-3">
            <div className="w-8 h-8 rounded-full overflow-hidden flex-shrink-0">
              <img src={logo} alt="Car Assistant AI" className="w-full h-full object-cover" />
            </div>
            <div className="bg-gray-800 border border-gray-700 rounded-2xl rounded-tl-sm">
              <TypingDots />
            </div>
          </div>
        )}

        <div ref={bottomRef} />
      </div>

      {/* Suggestion chips */}
      {showSuggestions && suggestions.length > 0 && (
        <div className="px-4 pb-2 flex flex-wrap gap-2">
          {suggestions.slice(0, 8).map((s) => (
            <button
              key={s}
              onClick={() => send(s)}
              className="text-xs bg-gray-800 border border-gray-700 text-gray-300 hover:border-blue-500 hover:text-white px-3 py-1.5 rounded-full transition-colors"
            >
              {s}
            </button>
          ))}
        </div>
      )}

      {/* Input bar */}
      <div className="bg-gray-900 border-t border-gray-800 px-4 py-3">
        <div className="max-w-4xl mx-auto flex gap-2 items-center">
          {/* Voice button */}
          <button
            onClick={startVoice}
            title="Voice input"
            className={`p-2.5 rounded-xl border transition-colors text-lg flex-shrink-0 ${
              listening
                ? 'border-red-500 bg-red-500/20 text-red-400 animate-pulse'
                : 'border-gray-700 text-gray-500 hover:text-white hover:border-gray-500'
            }`}
          >
            🎤
          </button>

          {/* Text input */}
          <input
            ref={inputRef}
            type="text"
            value={input}
            onChange={(e) => setInput(e.target.value)}
            onKeyDown={(e) => e.key === 'Enter' && !e.shiftKey && send(input)}
            placeholder="Type your car number or describe a problem…"
            disabled={loading}
            className="flex-1 bg-gray-800 border border-gray-700 rounded-xl px-4 py-2.5 text-white text-sm placeholder-gray-500 focus:outline-none focus:border-blue-500 transition-colors disabled:opacity-50"
          />

          {/* Send button */}
          <button
            onClick={() => send(input)}
            disabled={loading || !input.trim()}
            className="bg-blue-600 hover:bg-blue-500 disabled:opacity-40 disabled:cursor-not-allowed text-white px-4 py-2.5 rounded-xl text-sm font-medium transition-colors flex-shrink-0"
          >
            {loading ? '…' : 'Send'}
          </button>
        </div>
      </div>
    </div>
  )
}
