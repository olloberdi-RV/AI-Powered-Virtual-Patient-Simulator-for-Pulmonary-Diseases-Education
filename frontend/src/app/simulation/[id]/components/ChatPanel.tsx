'use client'

import { useEffect, useRef, useState } from 'react'
import type { ChatMessage } from '@/types'

interface ChatPanelProps {
  patientId: string
  messages: ChatMessage[]
  onSend: (message: string) => Promise<void>
  loading: boolean
}

export default function ChatPanel({ messages, onSend, loading }: ChatPanelProps) {
  const [input, setInput] = useState('')
  const bottomRef = useRef<HTMLDivElement>(null)

  useEffect(() => {
    bottomRef.current?.scrollIntoView({ behavior: 'smooth' })
  }, [messages, loading])

  async function handleSubmit(e: React.FormEvent) {
    e.preventDefault()
    const text = input.trim()
    if (!text || loading) return
    setInput('')
    await onSend(text)
  }

  return (
    <div className="flex flex-col h-full">
      {/* Messages */}
      <div className="flex-1 overflow-y-auto p-4 space-y-3">
        {messages.length === 0 && (
          <div className="flex flex-col items-center justify-center h-full text-center py-10">
            <div className="w-14 h-14 bg-blue-100 rounded-full flex items-center justify-center text-2xl mb-3">
              💬
            </div>
            <p className="text-gray-500 font-medium">Bemor bilan suhbatni boshlang</p>
            <p className="text-gray-400 text-sm mt-1">
              Savol yozing — bemor javob beradi
            </p>
          </div>
        )}

        {messages.map((msg, idx) => {
          const isStudent = msg.role === 'user'
          return (
            <div
              key={idx}
              className={`flex ${isStudent ? 'justify-end' : 'justify-start'}`}
            >
              {!isStudent && (
                <div className="w-8 h-8 rounded-full bg-gray-200 flex items-center justify-center text-sm mr-2 flex-shrink-0 mt-1">
                  🧑‍⚕️
                </div>
              )}
              <div
                className={`max-w-[75%] rounded-2xl px-4 py-3 text-sm leading-relaxed shadow-sm ${
                  isStudent
                    ? 'bg-blue-600 text-white rounded-tr-sm'
                    : 'bg-white text-gray-800 rounded-tl-sm border border-gray-100'
                }`}
              >
                {msg.content}
              </div>
              {isStudent && (
                <div className="w-8 h-8 rounded-full bg-blue-100 flex items-center justify-center text-sm ml-2 flex-shrink-0 mt-1">
                  👨‍🎓
                </div>
              )}
            </div>
          )
        })}

        {/* Loading bubble */}
        {loading && (
          <div className="flex justify-start">
            <div className="w-8 h-8 rounded-full bg-gray-200 flex items-center justify-center text-sm mr-2 flex-shrink-0 mt-1">
              🧑‍⚕️
            </div>
            <div className="bg-white border border-gray-100 rounded-2xl rounded-tl-sm px-4 py-3 shadow-sm">
              <div className="flex items-center gap-1.5">
                <span className="text-xs text-gray-500">Bemor javob yozmoqda</span>
                <span className="flex gap-1">
                  {[0, 1, 2].map((i) => (
                    <span
                      key={i}
                      className="w-1.5 h-1.5 bg-gray-400 rounded-full animate-bounce"
                      style={{ animationDelay: `${i * 0.15}s` }}
                    />
                  ))}
                </span>
              </div>
            </div>
          </div>
        )}

        <div ref={bottomRef} />
      </div>

      {/* Input */}
      <div className="border-t border-gray-100 p-3 bg-white">
        <form onSubmit={handleSubmit} className="flex gap-2">
          <input
            type="text"
            value={input}
            onChange={(e) => setInput(e.target.value)}
            placeholder="Bemorga savol bering yoki anamnez yig'ing..."
            disabled={loading}
            className="flex-1 px-4 py-2.5 rounded-xl border border-gray-200 text-sm focus:outline-none focus:ring-2 focus:ring-blue-300 focus:border-blue-400 disabled:bg-gray-50 disabled:text-gray-400"
          />
          <button
            type="submit"
            disabled={!input.trim() || loading}
            className="px-4 py-2.5 bg-blue-600 hover:bg-blue-700 disabled:bg-gray-200 disabled:text-gray-400 text-white rounded-xl transition-colors flex items-center gap-1.5 text-sm font-medium"
          >
            <svg className="w-4 h-4" fill="currentColor" viewBox="0 0 20 20">
              <path d="M10.894 2.553a1 1 0 00-1.788 0l-7 14a1 1 0 001.169 1.409l5-1.429A1 1 0 009 15.571V11a1 1 0 112 0v4.571a1 1 0 00.725.962l5 1.428a1 1 0 001.17-1.408l-7-14z" />
            </svg>
            Yuborish
          </button>
        </form>
      </div>
    </div>
  )
}
