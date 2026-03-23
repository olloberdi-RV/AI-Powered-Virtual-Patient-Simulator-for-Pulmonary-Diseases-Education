'use client'

import { useState } from 'react'
import { evaluateDiagnosis } from '@/lib/api'
import type { DiagnosisResult } from '@/types'

interface DiagnosisFormProps {
  patientId: string
}

function ScoreBadge({ score }: { score: number }) {
  const color =
    score >= 70 ? 'text-emerald-700 bg-emerald-100 border-emerald-300'
    : score >= 40 ? 'text-amber-700 bg-amber-100 border-amber-300'
    : 'text-red-700 bg-red-100 border-red-300'
  const label =
    score >= 70 ? "A'lo" : score >= 40 ? "Qoniqarli" : "Yaxshilash kerak"

  return (
    <div className={`inline-flex items-center gap-2 px-4 py-2 rounded-full border font-bold text-lg ${color}`}>
      <span>{score}%</span>
      <span className="text-sm font-medium">{label}</span>
    </div>
  )
}

function FeedbackAccordion({ feedback }: { feedback: DiagnosisResult['feedback'] }) {
  const [open, setOpen] = useState<string | null>(null)

  const sections = [
    { key: 'pathogenesis', label: 'Patogenez', icon: '🧬', content: feedback.pathogenesis },
    {
      key: 'diagnostic_criteria',
      label: 'Diagnostik mezonlar',
      icon: '📋',
      content: feedback.diagnostic_criteria,
    },
    {
      key: 'references',
      label: 'Adabiyotlar',
      icon: '📚',
      content: Array.isArray(feedback.references)
        ? feedback.references.join('\n• ')
        : String(feedback.references),
    },
  ]

  return (
    <div className="space-y-2 mt-3">
      {sections.map((s) => (
        <div key={s.key} className="border border-gray-100 rounded-xl overflow-hidden">
          <button
            className="w-full flex items-center justify-between px-4 py-3 bg-gray-50 hover:bg-gray-100 transition-colors text-left"
            onClick={() => setOpen(open === s.key ? null : s.key)}
          >
            <span className="flex items-center gap-2 text-sm font-medium text-gray-700">
              <span>{s.icon}</span>
              {s.label}
            </span>
            <svg
              className={`w-4 h-4 text-gray-400 transition-transform ${
                open === s.key ? 'rotate-180' : ''
              }`}
              fill="none"
              viewBox="0 0 24 24"
              stroke="currentColor"
            >
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M19 9l-7 7-7-7" />
            </svg>
          </button>
          {open === s.key && (
            <div className="px-4 py-3 bg-white text-sm text-gray-700 leading-relaxed whitespace-pre-line">
              {s.content ? `• ${s.content}` : 'Ma\'lumot mavjud emas'}
            </div>
          )}
        </div>
      ))}
    </div>
  )
}

export default function DiagnosisForm({ patientId }: DiagnosisFormProps) {
  const [primary, setPrimary] = useState('')
  const [differentials, setDifferentials] = useState(['', '', ''])
  const [loading, setLoading] = useState(false)
  const [result, setResult] = useState<DiagnosisResult | null>(null)
  const [error, setError] = useState<string | null>(null)

  function setDiff(idx: number, value: string) {
    setDifferentials((prev) => prev.map((d, i) => (i === idx ? value : d)))
  }

  async function handleSubmit(e: React.FormEvent) {
    e.preventDefault()
    if (!primary.trim()) return
    setLoading(true)
    setError(null)
    setResult(null)
    try {
      const filtered = differentials.filter((d) => d.trim())
      const res = await evaluateDiagnosis(patientId, primary.trim(), filtered)
      setResult(res)
    } catch {
      setError("Tashxisni baholashda xatolik yuz berdi. Qaytadan urinib ko'ring.")
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="p-4">
      <div className="flex items-center gap-2 mb-4">
        <span className="text-xl">🩺</span>
        <h3 className="text-base font-bold text-gray-800">Diagnostika</h3>
      </div>

      <form onSubmit={handleSubmit} className="space-y-4">
        {/* Primary Diagnosis */}
        <div>
          <label className="block text-xs font-semibold text-gray-600 uppercase tracking-wide mb-1.5">
            Asosiy tashxis <span className="text-red-400">*</span>
          </label>
          <input
            type="text"
            value={primary}
            onChange={(e) => setPrimary(e.target.value)}
            placeholder="Masalan: Jamiyatda orttirilgan pnevmoniya..."
            required
            className="w-full px-3 py-2.5 rounded-xl border border-gray-200 text-sm focus:outline-none focus:ring-2 focus:ring-blue-300 focus:border-blue-400"
          />
        </div>

        {/* Differential Diagnoses */}
        <div>
          <label className="block text-xs font-semibold text-gray-600 uppercase tracking-wide mb-1.5">
            Qo&apos;shimcha tashxislar (Differentsial)
          </label>
          <div className="space-y-2">
            {differentials.map((d, i) => (
              <div key={i} className="flex items-center gap-2">
                <span className="w-5 h-5 rounded-full bg-gray-100 text-gray-500 text-xs flex items-center justify-center flex-shrink-0 font-medium">
                  {i + 1}
                </span>
                <input
                  type="text"
                  value={d}
                  onChange={(e) => setDiff(i, e.target.value)}
                  placeholder={`${i + 1}-tashxis...`}
                  className="flex-1 px-3 py-2 rounded-xl border border-gray-200 text-sm focus:outline-none focus:ring-2 focus:ring-blue-200 focus:border-blue-300"
                />
              </div>
            ))}
          </div>
        </div>

        {/* Submit */}
        <button
          type="submit"
          disabled={!primary.trim() || loading}
          className="w-full py-3 bg-blue-600 hover:bg-blue-700 disabled:bg-gray-200 disabled:text-gray-400 text-white rounded-xl font-semibold text-sm transition-colors flex items-center justify-center gap-2"
        >
          {loading ? (
            <>
              <svg className="animate-spin w-4 h-4" fill="none" viewBox="0 0 24 24">
                <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4" />
                <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4z" />
              </svg>
              Baholanmoqda...
            </>
          ) : (
            <>
              <span>📊</span>
              Baholash
            </>
          )}
        </button>
      </form>

      {/* Error */}
      {error && (
        <div className="mt-4 p-3 bg-red-50 border border-red-100 rounded-xl text-red-600 text-sm">
          {error}
        </div>
      )}

      {/* Result */}
      {result && (
        <div className="mt-6 space-y-4">
          <div className="border-t border-gray-100 pt-4">
            <h4 className="text-sm font-bold text-gray-700 mb-3 flex items-center gap-2">
              <span>📈</span>
              Baholash natijalari
            </h4>

            {/* Score and correct/incorrect */}
            <div className="flex items-center gap-3 mb-4 flex-wrap">
              <ScoreBadge score={result.accuracy_score} />
              <span
                className={`inline-flex items-center gap-1.5 px-3 py-1.5 rounded-full text-sm font-medium ${
                  result.is_correct
                    ? 'bg-emerald-100 text-emerald-700 border border-emerald-200'
                    : 'bg-red-100 text-red-700 border border-red-200'
                }`}
              >
                {result.is_correct ? '✅ To\'g\'ri tashxis' : '❌ Noto\'g\'ri tashxis'}
              </span>
            </div>

            {/* Clinical thinking score */}
            <div className="mb-4">
              <div className="flex justify-between text-xs text-gray-500 mb-1">
                <span>Klinik fikrlash (Clinical Thinking)</span>
                <span>{result.clinical_thinking_score}%</span>
              </div>
              <div className="w-full bg-gray-100 rounded-full h-2">
                <div
                  className={`h-2 rounded-full transition-all ${
                    result.clinical_thinking_score >= 70
                      ? 'bg-emerald-500'
                      : result.clinical_thinking_score >= 40
                      ? 'bg-amber-500'
                      : 'bg-red-500'
                  }`}
                  style={{ width: `${result.clinical_thinking_score}%` }}
                />
              </div>
            </div>

            {/* Correct diagnosis */}
            <div className="p-3 bg-blue-50 rounded-xl border border-blue-100 mb-3">
              <p className="text-xs font-bold text-blue-600 uppercase mb-1">To&apos;g&apos;ri tashxis</p>
              <p className="text-sm text-blue-800 font-semibold">{result.correct_diagnosis}</p>
            </div>

            {/* Explanation */}
            <div className="p-3 bg-gray-50 rounded-xl border border-gray-100 mb-3">
              <p className="text-xs font-bold text-gray-500 uppercase mb-1">Tushuntirish</p>
              <p className="text-sm text-gray-700 leading-relaxed">{result.explanation}</p>
            </div>

            {/* Error analysis */}
            <div className="p-3 bg-amber-50 rounded-xl border border-amber-100 mb-3">
              <p className="text-xs font-bold text-amber-600 uppercase mb-1">Xatolar tahlili</p>
              <p className="text-sm text-amber-800 leading-relaxed">{result.error_analysis}</p>
            </div>

            {/* Feedback accordion */}
            <div>
              <p className="text-xs font-bold text-gray-500 uppercase mb-1">
                Qo&apos;shimcha ma&apos;lumotlar
              </p>
              <FeedbackAccordion feedback={result.feedback} />
            </div>
          </div>
        </div>
      )}
    </div>
  )
}
