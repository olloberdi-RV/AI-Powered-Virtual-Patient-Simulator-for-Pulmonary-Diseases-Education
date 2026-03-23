'use client'

import { useEffect, useState } from 'react'
import { useRouter } from 'next/navigation'
import Link from 'next/link'
import { getPatient, sendChatMessage } from '@/lib/api'
import type { Patient, ChatMessage } from '@/types'
import PatientInfo from './components/PatientInfo'
import ChatPanel from './components/ChatPanel'
import ExaminationPanel from './components/ExaminationPanel'
import DiagnosisForm from './components/DiagnosisForm'

type RightTab = 'examination' | 'diagnosis'

export default function SimulationPage({ params }: { params: { id: string } }) {
  const router = useRouter()
  const patientId = params.id

  const [patient, setPatient] = useState<Patient | null>(null)
  const [loadingPatient, setLoadingPatient] = useState(true)
  const [patientError, setPatientError] = useState<string | null>(null)

  const [messages, setMessages] = useState<ChatMessage[]>([])
  const [chatLoading, setChatLoading] = useState(false)

  const [rightTab, setRightTab] = useState<RightTab>('examination')
  const [leftOpen, setLeftOpen] = useState(true)

  useEffect(() => {
    async function load() {
      try {
        const p = await getPatient(patientId)
        setPatient(p)
      } catch {
        setPatientError("Bemor ma'lumotlarini yuklab bo'lmadi.")
      } finally {
        setLoadingPatient(false)
      }
    }
    load()
  }, [patientId])

  async function handleSend(message: string) {
    const userMsg: ChatMessage = { role: 'user', content: message }
    setMessages((prev) => [...prev, userMsg])
    setChatLoading(true)
    try {
      const response = await sendChatMessage(patientId, messages, message)
      setMessages((prev) => [...prev, { role: 'assistant', content: response }])
    } catch {
      setMessages((prev) => [
        ...prev,
        {
          role: 'assistant',
          content: "Uzr, javob berishda xatolik yuz berdi. Qaytadan urinib ko'ring.",
        },
      ])
    } finally {
      setChatLoading(false)
    }
  }

  if (loadingPatient) {
    return (
      <div className="min-h-screen flex items-center justify-center bg-gray-50">
        <div className="text-center">
          <svg className="animate-spin w-10 h-10 text-blue-500 mx-auto mb-4" fill="none" viewBox="0 0 24 24">
            <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4" />
            <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4z" />
          </svg>
          <p className="text-gray-500">Bemor ma&apos;lumotlari yuklanmoqda...</p>
        </div>
      </div>
    )
  }

  if (patientError || !patient) {
    return (
      <div className="min-h-screen flex items-center justify-center bg-gray-50">
        <div className="text-center max-w-md mx-auto px-4">
          <div className="text-5xl mb-4">⚠️</div>
          <h2 className="text-xl font-bold text-gray-800 mb-2">Xatolik yuz berdi</h2>
          <p className="text-gray-500 mb-6">{patientError}</p>
          <Link
            href="/"
            className="inline-flex items-center gap-2 px-6 py-3 bg-blue-600 text-white rounded-xl font-medium hover:bg-blue-700 transition-colors"
          >
            ← Bosh sahifaga qaytish
          </Link>
        </div>
      </div>
    )
  }

  return (
    <div className="h-screen flex flex-col bg-gray-100 overflow-hidden">
      {/* Top header */}
      <header className="bg-white border-b border-gray-200 shadow-sm flex-shrink-0">
        <div className="flex items-center gap-3 px-4 py-3">
          <button
            onClick={() => router.push('/')}
            className="p-2 rounded-lg hover:bg-gray-100 transition-colors text-gray-500"
            title="Bosh sahifaga qaytish"
          >
            <svg className="w-5 h-5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M15 19l-7-7 7-7" />
            </svg>
          </button>
          <div className="w-8 h-8 bg-blue-600 rounded-lg flex items-center justify-center text-white text-base">
            🏥
          </div>
          <div className="flex-1 min-w-0">
            <h1 className="font-bold text-gray-900 text-sm truncate">
              Bemor: {patient.name}
            </h1>
            <p className="text-xs text-gray-400">
              {patient.age} yosh &bull; Virtual simulyatsiya
            </p>
          </div>
          <div className="hidden sm:flex items-center gap-2">
            <span className="inline-flex items-center gap-1 bg-green-100 text-green-700 text-xs px-2.5 py-1 rounded-full font-medium">
              <span className="w-1.5 h-1.5 rounded-full bg-green-500" />
              Faol
            </span>
          </div>
          <button
            onClick={() => setLeftOpen(!leftOpen)}
            className="sm:hidden p-2 rounded-lg hover:bg-gray-100 transition-colors text-gray-500"
          >
            <svg className="w-5 h-5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M4 6h16M4 12h16M4 18h16" />
            </svg>
          </button>
        </div>
      </header>

      {/* Main 3-column layout */}
      <div className="flex flex-1 overflow-hidden">
        {/* Left: Patient Info */}
        <aside
          className={`${
            leftOpen ? 'w-64' : 'w-0 overflow-hidden'
          } flex-shrink-0 bg-white border-r border-gray-200 transition-all duration-200 flex flex-col`}
        >
          <div className="p-4 border-b border-gray-100">
            <h2 className="text-xs font-bold text-gray-500 uppercase tracking-wide flex items-center gap-1.5">
              <span>👤</span> Bemor ma&apos;lumotlari
            </h2>
          </div>
          <div className="flex-1 overflow-y-auto p-4">
            <PatientInfo patient={patient} />
          </div>
        </aside>

        {/* Center: Chat */}
        <main className="flex-1 flex flex-col bg-gray-50 overflow-hidden min-w-0">
          <div className="px-4 py-2.5 bg-white border-b border-gray-100 flex items-center justify-between">
            <div className="flex items-center gap-2">
              <button
                onClick={() => setLeftOpen(!leftOpen)}
                className="p-1.5 rounded-lg hover:bg-gray-100 transition-colors text-gray-400"
                title={leftOpen ? "Panel yopish" : "Panel ochish"}
              >
                <svg className="w-4 h-4" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M4 6h16M4 12h16M4 18h7" />
                </svg>
              </button>
              <span className="text-sm font-semibold text-gray-700">Bemor bilan suhbat</span>
            </div>
            <span className="text-xs text-gray-400">{messages.length} xabar</span>
          </div>

          <div className="flex-1 overflow-hidden">
            <ChatPanel
              patientId={patientId}
              messages={messages}
              onSend={handleSend}
              loading={chatLoading}
            />
          </div>
        </main>

        {/* Right: Examination + Diagnosis */}
        <aside className="w-80 flex-shrink-0 bg-white border-l border-gray-200 flex flex-col overflow-hidden">
          {/* Right panel tabs */}
          <div className="flex border-b border-gray-100">
            <button
              onClick={() => setRightTab('examination')}
              className={`flex-1 py-3 text-xs font-semibold flex items-center justify-center gap-1.5 border-b-2 transition-colors ${
                rightTab === 'examination'
                  ? 'border-blue-500 text-blue-600 bg-blue-50'
                  : 'border-transparent text-gray-500 hover:text-gray-700 hover:bg-gray-50'
              }`}
            >
              <span>🔬</span>
              Tekshiruvlar
            </button>
            <button
              onClick={() => setRightTab('diagnosis')}
              className={`flex-1 py-3 text-xs font-semibold flex items-center justify-center gap-1.5 border-b-2 transition-colors ${
                rightTab === 'diagnosis'
                  ? 'border-blue-500 text-blue-600 bg-blue-50'
                  : 'border-transparent text-gray-500 hover:text-gray-700 hover:bg-gray-50'
              }`}
            >
              <span>📋</span>
              Tashxis
            </button>
          </div>

          {/* Right panel content */}
          <div className="flex-1 overflow-y-auto">
            {rightTab === 'examination' ? (
              <ExaminationPanel patientId={patientId} />
            ) : (
              <DiagnosisForm patientId={patientId} />
            )}
          </div>
        </aside>
      </div>
    </div>
  )
}
