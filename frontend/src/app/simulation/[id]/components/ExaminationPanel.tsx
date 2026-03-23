'use client'

import { useState } from 'react'
import { requestExamination } from '@/lib/api'
import type {
  VitalSigns,
  PhysicalExam,
  LabResults,
  Spirometry,
  ExaminationResult,
} from '@/types'

interface ExaminationPanelProps {
  patientId: string
}

type TabKey = 'vital_signs' | 'auskultatsiya' | 'lab_results' | 'rentgen_kt' | 'spirometriya'

const TABS: { key: TabKey; label: string; icon: string }[] = [
  { key: 'vital_signs', label: 'Vital Belgilar', icon: '❤️' },
  { key: 'auskultatsiya', label: 'Auskultatsiya', icon: '🩺' },
  { key: 'lab_results', label: 'Laborator', icon: '🧪' },
  { key: 'rentgen_kt', label: 'Rentgen/KT', icon: '🩻' },
  { key: 'spirometriya', label: 'Spirometriya', icon: '📊' },
]

function VitalSignsView({ data }: { data: VitalSigns }) {
  const items = [
    {
      label: 'Harorat (T)',
      value: data.temperature != null ? `${data.temperature}°C` : '—',
      icon: '🌡️',
      normal: data.temperature != null && data.temperature >= 36.0 && data.temperature <= 37.2,
    },
    {
      label: "Qon bosimi (AQB)",
      value: data.blood_pressure ?? '—',
      icon: '💉',
      normal: true,
    },
    {
      label: 'Yurak urishi (HR)',
      value: data.heart_rate != null ? `${data.heart_rate} ur/min` : '—',
      icon: '💓',
      normal: data.heart_rate != null && data.heart_rate >= 60 && data.heart_rate <= 100,
    },
    {
      label: "Nafas tezligi (RR)",
      value: data.respiratory_rate != null ? `${data.respiratory_rate} nafas/min` : '—',
      icon: '🌬️',
      normal: data.respiratory_rate != null && data.respiratory_rate >= 12 && data.respiratory_rate <= 20,
    },
    {
      label: 'SpO₂',
      value: data.spo2 != null ? `${data.spo2}%` : '—',
      icon: '🩸',
      normal: data.spo2 != null && data.spo2 >= 95,
    },
  ]

  return (
    <div className="grid grid-cols-1 gap-3">
      {items.map((item) => (
        <div
          key={item.label}
          className="flex items-center justify-between p-3 bg-gray-50 rounded-xl border border-gray-100"
        >
          <div className="flex items-center gap-2">
            <span className="text-lg">{item.icon}</span>
            <span className="text-sm text-gray-600">{item.label}</span>
          </div>
          <div className="flex items-center gap-2">
            <span className="font-semibold text-gray-800 text-sm">{item.value}</span>
            <span
              className={`w-2 h-2 rounded-full ${
                item.normal ? 'bg-emerald-400' : 'bg-red-400'
              }`}
            />
          </div>
        </div>
      ))}
    </div>
  )
}

function PhysicalExamView({ data }: { data: PhysicalExam }) {
  const entries = Object.entries(data).filter(([, v]) => v != null && v !== '')
  const labelMap: Record<string, string> = {
    auscultation: "Auskultatsiya",
    percussion: "Perkussiya",
    inspection: "Ko'rikda",
    palpation: "Palpatsiya",
  }
  return (
    <div className="space-y-3">
      {entries.map(([key, val]) => (
        <div key={key} className="p-3 bg-gray-50 rounded-xl border border-gray-100">
          <p className="text-xs font-semibold text-gray-500 uppercase tracking-wide mb-1">
            {labelMap[key] ?? key}
          </p>
          <p className="text-sm text-gray-800">{String(val)}</p>
        </div>
      ))}
    </div>
  )
}

function LabResultsView({ data }: { data: LabResults }) {
  return (
    <div className="space-y-4">
      {data.cbc && (
        <div>
          <h4 className="text-xs font-bold text-gray-500 uppercase tracking-wide mb-2">
            Qon umumiy tahlili (CBC)
          </h4>
          <div className="grid grid-cols-2 gap-2">
            {Object.entries(data.cbc).map(([k, v]) => (
              <div key={k} className="p-2 bg-gray-50 rounded-lg border border-gray-100 text-xs">
                <span className="text-gray-500 uppercase">{k}:</span>{' '}
                <span className="font-semibold text-gray-800">{String(v)}</span>
              </div>
            ))}
          </div>
        </div>
      )}
      {data.crp != null && (
        <div className="p-3 bg-gray-50 rounded-xl border border-gray-100">
          <span className="text-xs text-gray-500">CRP (C-reaktiv oqsil):</span>{' '}
          <span className="font-semibold text-sm text-gray-800">{data.crp} mg/L</span>
        </div>
      )}
      {data.esr != null && (
        <div className="p-3 bg-gray-50 rounded-xl border border-gray-100">
          <span className="text-xs text-gray-500">EChT (ESR):</span>{' '}
          <span className="font-semibold text-sm text-gray-800">{data.esr} mm/soat</span>
        </div>
      )}
      {data.abg && (
        <div>
          <h4 className="text-xs font-bold text-gray-500 uppercase tracking-wide mb-2">
            Arterial qon gazlari (ABG)
          </h4>
          <div className="grid grid-cols-2 gap-2">
            {Object.entries(data.abg).map(([k, v]) => (
              <div key={k} className="p-2 bg-gray-50 rounded-lg border border-gray-100 text-xs">
                <span className="text-gray-500 uppercase">{k}:</span>{' '}
                <span className="font-semibold text-gray-800">{String(v)}</span>
              </div>
            ))}
          </div>
        </div>
      )}
      {data.sputum && (
        <div className="p-3 bg-gray-50 rounded-xl border border-gray-100">
          <p className="text-xs font-bold text-gray-500 uppercase mb-1">Balg&apos;am tahlili (Sputum)</p>
          <p className="text-sm text-gray-800">{data.sputum}</p>
        </div>
      )}
      {/* Additional fields not specifically handled */}
      {Object.entries(data)
        .filter(([k]) => !['cbc', 'crp', 'esr', 'abg', 'sputum'].includes(k))
        .map(([k, v]) => (
          <div key={k} className="p-3 bg-gray-50 rounded-xl border border-gray-100">
            <span className="text-xs text-gray-500 uppercase">{k}:</span>{' '}
            <span className="font-semibold text-sm text-gray-800">{String(v)}</span>
          </div>
        ))}
    </div>
  )
}

function SpirometryView({ data }: { data: Spirometry }) {
  const metrics = [
    {
      label: 'FEV₁',
      value: data.fev1 != null ? `${data.fev1} L` : '—',
      percent: data.fev1_percent_predicted,
    },
    {
      label: 'FVC',
      value: data.fvc != null ? `${data.fvc} L` : '—',
      percent: data.fvc_percent_predicted,
    },
    {
      label: 'FEV₁/FVC',
      value: data.fev1_fvc_ratio != null ? `${data.fev1_fvc_ratio}` : '—',
      percent: null,
    },
  ]
  return (
    <div className="space-y-3">
      {metrics.map((m) => (
        <div
          key={m.label}
          className="p-3 bg-gray-50 rounded-xl border border-gray-100"
        >
          <div className="flex justify-between items-start mb-1">
            <span className="text-sm font-semibold text-gray-700">{m.label}</span>
            <span className="font-bold text-gray-900">{m.value}</span>
          </div>
          {m.percent != null && (
            <div className="mt-2">
              <div className="flex justify-between text-xs text-gray-500 mb-1">
                <span>Me&apos;yordan ulushi</span>
                <span>{m.percent}%</span>
              </div>
              <div className="w-full bg-gray-200 rounded-full h-1.5">
                <div
                  className={`h-1.5 rounded-full ${
                    m.percent >= 80
                      ? 'bg-emerald-500'
                      : m.percent >= 60
                      ? 'bg-amber-500'
                      : 'bg-red-500'
                  }`}
                  style={{ width: `${Math.min(m.percent, 100)}%` }}
                />
              </div>
            </div>
          )}
        </div>
      ))}
      {data.interpretation && (
        <div className="p-3 bg-blue-50 rounded-xl border border-blue-100">
          <p className="text-xs font-bold text-blue-600 uppercase mb-1">Xulosa (Interpretation)</p>
          <p className="text-sm text-blue-800">{data.interpretation}</p>
        </div>
      )}
    </div>
  )
}

function ImagingView({ data }: { data: string }) {
  return (
    <div className="p-4 bg-gray-50 rounded-xl border border-gray-100">
      <div className="flex items-center gap-2 mb-3">
        <span className="text-xl">🩻</span>
        <span className="text-sm font-semibold text-gray-700">Tasvirlash natijasi</span>
      </div>
      <p className="text-sm text-gray-800 leading-relaxed">{data}</p>
    </div>
  )
}

export default function ExaminationPanel({ patientId }: ExaminationPanelProps) {
  const [activeTab, setActiveTab] = useState<TabKey>('vital_signs')
  const [results, setResults] = useState<Partial<Record<TabKey, ExaminationResult>>>({})
  const [loading, setLoading] = useState<Partial<Record<TabKey, boolean>>>({})
  const [errors, setErrors] = useState<Partial<Record<TabKey, string>>>({})

  async function handleTabClick(tab: TabKey) {
    setActiveTab(tab)
    if (results[tab] || loading[tab]) return
    setLoading((prev) => ({ ...prev, [tab]: true }))
    setErrors((prev) => ({ ...prev, [tab]: undefined }))
    try {
      const result = await requestExamination(patientId, tab)
      setResults((prev) => ({ ...prev, [tab]: result }))
    } catch {
      setErrors((prev) => ({
        ...prev,
        [tab]: "Tekshiruv natijalarini olishda xatolik yuz berdi.",
      }))
    } finally {
      setLoading((prev) => ({ ...prev, [tab]: false }))
    }
  }

  function renderContent(tab: TabKey) {
    if (loading[tab]) {
      return (
        <div className="flex flex-col items-center justify-center py-12 text-gray-400">
          <svg className="animate-spin w-8 h-8 mb-3 text-blue-400" fill="none" viewBox="0 0 24 24">
            <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4" />
            <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4z" />
          </svg>
          <span className="text-sm">Natijalar yuklanmoqda...</span>
        </div>
      )
    }
    if (errors[tab]) {
      return (
        <div className="p-4 bg-red-50 rounded-xl border border-red-100 text-red-600 text-sm">
          {errors[tab]}
        </div>
      )
    }
    const res = results[tab]
    if (!res) {
      return (
        <div className="flex flex-col items-center justify-center py-12 text-gray-400 text-sm">
          <span className="text-3xl mb-2">🔍</span>
          <span>Tekshiruvni boshlash uchun yuqoridagi tabni bosing</span>
        </div>
      )
    }

    const result = res.result
    if (tab === 'vital_signs') return <VitalSignsView data={result as VitalSigns} />
    if (tab === 'auskultatsiya') return <PhysicalExamView data={result as PhysicalExam} />
    if (tab === 'lab_results') return <LabResultsView data={result as LabResults} />
    if (tab === 'rentgen_kt') return <ImagingView data={result as string} />
    if (tab === 'spirometriya') {
      if (typeof result === 'string') {
        return <p className="text-sm text-gray-600 p-3">{result}</p>
      }
      return <SpirometryView data={result as Spirometry} />
    }
    return null
  }

  return (
    <div className="flex flex-col h-full">
      {/* Tabs */}
      <div className="flex overflow-x-auto border-b border-gray-100 bg-white">
        {TABS.map((tab) => {
          const isActive = activeTab === tab.key
          const hasData = !!results[tab.key]
          return (
            <button
              key={tab.key}
              onClick={() => handleTabClick(tab.key)}
              className={`flex items-center gap-1.5 px-3 py-3 text-xs font-medium whitespace-nowrap border-b-2 transition-colors flex-1 justify-center ${
                isActive
                  ? 'border-blue-500 text-blue-600 bg-blue-50'
                  : 'border-transparent text-gray-500 hover:text-gray-700 hover:bg-gray-50'
              }`}
            >
              <span>{tab.icon}</span>
              <span>{tab.label}</span>
              {hasData && !isActive && (
                <span className="w-1.5 h-1.5 rounded-full bg-emerald-400" />
              )}
            </button>
          )
        })}
      </div>

      {/* Content */}
      <div className="flex-1 overflow-y-auto p-4">{renderContent(activeTab)}</div>
    </div>
  )
}
