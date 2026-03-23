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
    { label: 'Tana harorati (T)', value: data.tana_harorati ?? '—', icon: '🌡️' },
    { label: 'Arterial bosim (AQB)', value: data.arterial_bosim ?? '—', icon: '💉' },
    { label: 'Yurak urishi (HR)', value: data.yurak_urishi ?? '—', icon: '💓' },
    { label: 'Nafas soni (RR)', value: data.nafas_soni ?? '—', icon: '🌬️' },
    { label: 'SpO₂', value: data.spo2 ?? '—', icon: '🩸' },
  ]

  // Extra unknown keys not yet mapped
  const knownKeys = new Set(['tana_harorati', 'arterial_bosim', 'yurak_urishi', 'nafas_soni', 'spo2'])
  const extras = Object.entries(data).filter(([k]) => !knownKeys.has(k) && data[k] != null)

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
          <span className="font-semibold text-gray-800 text-sm">{item.value}</span>
        </div>
      ))}
      {extras.map(([k, v]) => (
        <div key={k} className="flex items-center justify-between p-3 bg-gray-50 rounded-xl border border-gray-100">
          <span className="text-sm text-gray-600">{k}</span>
          <span className="font-semibold text-gray-800 text-sm">{String(v)}</span>
        </div>
      ))}
    </div>
  )
}

function PhysicalExamView({ data }: { data: PhysicalExam }) {
  const labelMap: Record<string, string> = {
    auskultatsiya: 'Auskultatsiya',
    perkussiya: 'Perkussiya',
    umumiy_holat: "Umumiy holat",
  }
  const entries = Object.entries(data).filter(([, v]) => v != null && v !== '')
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
  const labelMap: Record<string, string> = {
    uqt: "Qon umumiy tahlili (UQT/CBC)",
    crp: "CRP (C-reaktiv oqsil)",
    esr: "EChT (ESR)",
    abg: "Arterial qon gazlari (ABG)",
    balgam_tahlili: "Balg'am tahlili (Sputum)",
  }
  const entries = Object.entries(data).filter(([, v]) => v != null && v !== '')
  return (
    <div className="space-y-3">
      {entries.map(([key, val]) => (
        <div key={key} className="p-3 bg-gray-50 rounded-xl border border-gray-100">
          <p className="text-xs font-bold text-gray-500 uppercase mb-1">
            {labelMap[key] ?? key}
          </p>
          <p className="text-sm text-gray-800 leading-relaxed">{String(val)}</p>
        </div>
      ))}
    </div>
  )
}

function SpirometryView({ data }: { data: Spirometry }) {
  const metrics = [
    { label: 'FEV₁', value: data.fev1 ?? '—' },
    { label: 'FVC', value: data.fvc ?? '—' },
    { label: 'FEV₁/FVC', value: data.fev1_fvc ?? '—' },
  ]
  return (
    <div className="space-y-3">
      {metrics.map((m) => (
        <div key={m.label} className="p-3 bg-gray-50 rounded-xl border border-gray-100">
          <div className="flex justify-between items-center">
            <span className="text-sm font-semibold text-gray-700">{m.label}</span>
            <span className="font-bold text-gray-900 text-sm">{m.value}</span>
          </div>
        </div>
      ))}
      {data.interpretation && (
        <div className="p-3 bg-blue-50 rounded-xl border border-blue-100">
          <p className="text-xs font-bold text-blue-600 uppercase mb-1">Xulosa (Interpretation)</p>
          <p className="text-sm text-blue-800 leading-relaxed">{data.interpretation}</p>
        </div>
      )}
      {/* Render any additional keys */}
      {Object.entries(data)
        .filter(([k]) => !['fev1', 'fvc', 'fev1_fvc', 'interpretation'].includes(k))
        .map(([k, v]) => (
          <div key={k} className="p-3 bg-gray-50 rounded-xl border border-gray-100">
            <span className="text-xs text-gray-500 uppercase">{k}:</span>{' '}
            <span className="text-sm text-gray-800">{String(v)}</span>
          </div>
        ))}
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
    if (tab === 'rentgen_kt') {
      return <ImagingView data={typeof result === 'string' ? result : JSON.stringify(result)} />
    }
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
