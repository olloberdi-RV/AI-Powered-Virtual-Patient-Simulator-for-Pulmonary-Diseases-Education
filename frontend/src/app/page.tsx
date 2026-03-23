'use client'

import { useState } from 'react'
import { useRouter } from 'next/navigation'
import { getPatients } from '@/lib/api'
import type { DiseaseType, DifficultyLevel } from '@/types'

const DISEASES: {
  value: DiseaseType
  label: string
  icon: string
  description: string
}[] = [
  {
    value: 'pnevmoniya',
    label: 'Pnevmoniya',
    icon: '🫁',
    description: 'Bakterial va viral o\'pka yallig\'lanishi',
  },
  {
    value: 'bronxial_astma',
    label: 'Bronxial Astma',
    icon: '💨',
    description: 'Surunkali nafas yo\'li kasalligi',
  },
  {
    value: 'koah',
    label: 'KOAH (COPD)',
    icon: '🌫️',
    description: 'Surunkali obstruktiv o\'pka kasalligi',
  },
  {
    value: 'sil',
    label: "O'pka Sili (Tuberkulyoz)",
    icon: '🦠',
    description: 'Mycobacterium tuberculosis infeksiyasi',
  },
  {
    value: 'opka_saratoni',
    label: "O'pka Saratoni",
    icon: '⚠️',
    description: "O'pka bronxogen karsinomasi",
  },
  {
    value: 'interstitsial',
    label: "Interstitsial O'pka Kasalliklari",
    icon: '🔬',
    description: "O'pka interstitsiyasining diffuz kasalliklari",
  },
]

const DIFFICULTIES: {
  value: DifficultyLevel
  label: string
  icon: string
  description: string
  color: string
  bg: string
  border: string
}[] = [
  {
    value: 'boshlangich',
    label: "Boshlang'ich",
    icon: '🟢',
    description: 'Klassik simptomlar',
    color: 'text-emerald-700',
    bg: 'bg-emerald-50',
    border: 'border-emerald-300',
  },
  {
    value: 'orta',
    label: "O'rta",
    icon: '🟡',
    description: 'Aralash belgilar',
    color: 'text-amber-700',
    bg: 'bg-amber-50',
    border: 'border-amber-300',
  },
  {
    value: 'yuqori',
    label: 'Yuqori',
    icon: '🔴',
    description: 'Atipik va komorbid holatlar',
    color: 'text-red-700',
    bg: 'bg-red-50',
    border: 'border-red-300',
  },
]

export default function HomePage() {
  const router = useRouter()
  const [selectedDisease, setSelectedDisease] = useState<DiseaseType | null>(null)
  const [selectedDifficulty, setSelectedDifficulty] = useState<DifficultyLevel | null>(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState<string | null>(null)

  async function handleStart() {
    if (!selectedDisease || !selectedDifficulty) return
    setLoading(true)
    setError(null)
    try {
      const patients = await getPatients(selectedDisease, selectedDifficulty)
      if (patients.length === 0) {
        setError("Bu parametrlar uchun bemor topilmadi. Boshqa parametrlarni tanlang.")
        return
      }
      const patient = patients[Math.floor(Math.random() * patients.length)]
      router.push(`/simulation/${patient.id}`)
    } catch {
      setError("Serverga ulanishda xatolik yuz berdi. Iltimos, qaytadan urinib ko'ring.")
    } finally {
      setLoading(false)
    }
  }

  const canStart = selectedDisease !== null && selectedDifficulty !== null

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 via-white to-blue-50">
      {/* Header */}
      <header className="bg-white border-b border-blue-100 shadow-sm">
        <div className="max-w-6xl mx-auto px-4 py-4 flex items-center gap-3">
          <div className="w-10 h-10 bg-blue-600 rounded-xl flex items-center justify-center text-white text-xl">
            🏥
          </div>
          <div>
            <h1 className="text-xl font-bold text-blue-900">Virtual Bemor Simulyatori</h1>
            <p className="text-xs text-blue-500">
              Sun&apos;iy intellekt asosida o&apos;pka kasalliklari ta&apos;limi
            </p>
          </div>
        </div>
      </header>

      <main className="max-w-6xl mx-auto px-4 py-10">
        {/* Hero */}
        <div className="text-center mb-12">
          <div className="inline-flex items-center gap-2 bg-blue-100 text-blue-700 px-4 py-2 rounded-full text-sm font-medium mb-6">
            <span>🎓</span>
            <span>Tibbiyot ta&apos;limi platformasi</span>
          </div>
          <h2 className="text-4xl font-extrabold text-gray-900 mb-4 leading-tight">
            O&apos;pka Kasalliklari bo&apos;yicha
            <br />
            <span className="text-blue-600">Virtual Bemor Simulyatori</span>
          </h2>
          <p className="text-lg text-gray-500 max-w-2xl mx-auto">
            Sun&apos;iy intellekt yordamida real klinik vaziyatlarda bemor bilan muloqot qiling,
            tekshiruvlar o&apos;tkazing va tashxis qo&apos;ying. Klinik fikrlashingizni
            rivojlantiring.
          </p>
        </div>

        {/* Disease Selection */}
        <section className="mb-10">
          <h3 className="text-lg font-semibold text-gray-700 mb-4 flex items-center gap-2">
            <span className="w-7 h-7 bg-blue-100 text-blue-600 rounded-full flex items-center justify-center text-sm font-bold">
              1
            </span>
            Kasallik turini tanlang
          </h3>
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4">
            {DISEASES.map((d) => {
              const isSelected = selectedDisease === d.value
              return (
                <button
                  key={d.value}
                  onClick={() => setSelectedDisease(d.value)}
                  className={`text-left p-5 rounded-2xl border-2 transition-all duration-200 hover:shadow-md group ${
                    isSelected
                      ? 'border-blue-500 bg-blue-50 shadow-md'
                      : 'border-gray-200 bg-white hover:border-blue-300'
                  }`}
                >
                  <div className="flex items-start gap-3">
                    <span className="text-3xl">{d.icon}</span>
                    <div>
                      <p
                        className={`font-semibold text-sm ${
                          isSelected ? 'text-blue-700' : 'text-gray-800'
                        }`}
                      >
                        {d.label}
                      </p>
                      <p className="text-xs text-gray-500 mt-0.5">{d.description}</p>
                    </div>
                  </div>
                  {isSelected && (
                    <div className="mt-3 flex items-center gap-1 text-blue-600 text-xs font-medium">
                      <svg className="w-4 h-4" fill="currentColor" viewBox="0 0 20 20">
                        <path
                          fillRule="evenodd"
                          d="M16.707 5.293a1 1 0 010 1.414l-8 8a1 1 0 01-1.414 0l-4-4a1 1 0 011.414-1.414L8 12.586l7.293-7.293a1 1 0 011.414 0z"
                          clipRule="evenodd"
                        />
                      </svg>
                      Tanlandi
                    </div>
                  )}
                </button>
              )
            })}
          </div>
        </section>

        {/* Difficulty Selection */}
        <section className="mb-10">
          <h3 className="text-lg font-semibold text-gray-700 mb-4 flex items-center gap-2">
            <span className="w-7 h-7 bg-blue-100 text-blue-600 rounded-full flex items-center justify-center text-sm font-bold">
              2
            </span>
            Qiyinlik darajasini tanlang
          </h3>
          <div className="grid grid-cols-1 sm:grid-cols-3 gap-4">
            {DIFFICULTIES.map((d) => {
              const isSelected = selectedDifficulty === d.value
              return (
                <button
                  key={d.value}
                  onClick={() => setSelectedDifficulty(d.value)}
                  className={`text-left p-5 rounded-2xl border-2 transition-all duration-200 hover:shadow-md ${
                    isSelected
                      ? `${d.border} ${d.bg} shadow-md`
                      : 'border-gray-200 bg-white hover:border-gray-300'
                  }`}
                >
                  <div className="flex items-center gap-3 mb-2">
                    <span className="text-2xl">{d.icon}</span>
                    <span
                      className={`font-semibold ${isSelected ? d.color : 'text-gray-800'}`}
                    >
                      {d.label}
                    </span>
                  </div>
                  <p className="text-sm text-gray-500">{d.description}</p>
                  {isSelected && (
                    <div className={`mt-2 text-xs font-medium ${d.color}`}>✓ Tanlandi</div>
                  )}
                </button>
              )
            })}
          </div>
        </section>

        {/* Error */}
        {error && (
          <div className="mb-6 p-4 bg-red-50 border border-red-200 rounded-xl text-red-700 text-sm flex items-start gap-2">
            <span className="mt-0.5">⚠️</span>
            <span>{error}</span>
          </div>
        )}

        {/* Start Button */}
        <div className="flex justify-center">
          <button
            onClick={handleStart}
            disabled={!canStart || loading}
            className={`px-10 py-4 rounded-2xl font-bold text-lg transition-all duration-200 flex items-center gap-3 ${
              canStart && !loading
                ? 'bg-blue-600 hover:bg-blue-700 text-white shadow-lg hover:shadow-xl active:scale-95'
                : 'bg-gray-200 text-gray-400 cursor-not-allowed'
            }`}
          >
            {loading ? (
              <>
                <svg
                  className="animate-spin w-5 h-5"
                  fill="none"
                  viewBox="0 0 24 24"
                >
                  <circle
                    className="opacity-25"
                    cx="12"
                    cy="12"
                    r="10"
                    stroke="currentColor"
                    strokeWidth="4"
                  />
                  <path
                    className="opacity-75"
                    fill="currentColor"
                    d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4z"
                  />
                </svg>
                Bemor yuklanmoqda...
              </>
            ) : (
              <>
                <span>🩺</span>
                Simulyatsiyani boshlash
              </>
            )}
          </button>
        </div>

        {!canStart && (
          <p className="text-center text-sm text-gray-400 mt-3">
            Davom etish uchun kasallik turi va qiyinlik darajasini tanlang
          </p>
        )}

        {/* Info cards */}
        <div className="mt-16 grid grid-cols-1 sm:grid-cols-3 gap-6">
          {[
            {
              icon: '💬',
              title: 'Real muloqot',
              desc: "Bemor bilan o'zbek tilida suhbat qiling",
            },
            {
              icon: '🔬',
              title: 'Klinik tekshiruvlar',
              desc: 'Vital belgilar, laborator va vizualizatsiya natijalarini oling',
            },
            {
              icon: '📊',
              title: 'Tashxis baholash',
              desc: "AI professor tashxisingizni baholaydi va fikr-mulohaza beradi",
            },
          ].map((card) => (
            <div
              key={card.title}
              className="bg-white rounded-2xl p-6 border border-gray-100 shadow-sm text-center"
            >
              <div className="text-3xl mb-3">{card.icon}</div>
              <h4 className="font-semibold text-gray-800 mb-2">{card.title}</h4>
              <p className="text-sm text-gray-500">{card.desc}</p>
            </div>
          ))}
        </div>
      </main>
    </div>
  )
}
