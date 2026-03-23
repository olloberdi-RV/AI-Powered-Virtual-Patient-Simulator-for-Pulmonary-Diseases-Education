'use client'

import { useState } from 'react'
import type { Patient } from '@/types'

interface PatientInfoProps {
  patient: Patient
}

const GENDER_LABEL: Record<string, string> = {
  erkak: 'Erkak',
  ayol: 'Ayol',
  male: 'Erkak',
  female: 'Ayol',
}

const DISEASE_LABEL: Record<string, string> = {
  pnevmoniya: 'Pnevmoniya',
  bronxial_astma: 'Bronxial Astma',
  koah: 'KOAH (COPD)',
  sil: "O'pka Sili",
  opka_saratoni: "O'pka Saratoni",
  interstitsial: "Interstitsial O'pka Kasalligi",
}

const DIFFICULTY_CONFIG: Record<string, { label: string; color: string; bg: string }> = {
  boshlangich: { label: "Boshlang'ich", color: 'text-emerald-700', bg: 'bg-emerald-100' },
  orta: { label: "O'rta", color: 'text-amber-700', bg: 'bg-amber-100' },
  yuqori: { label: 'Yuqori', color: 'text-red-700', bg: 'bg-red-100' },
}

export default function PatientInfo({ patient }: PatientInfoProps) {
  const [historyOpen, setHistoryOpen] = useState(false)

  const difficulty = DIFFICULTY_CONFIG[patient.difficulty] ?? {
    label: patient.difficulty,
    color: 'text-gray-700',
    bg: 'bg-gray-100',
  }

  return (
    <div className="space-y-4">
      {/* Avatar + Name */}
      <div className="flex items-center gap-3">
        <div className="w-12 h-12 rounded-full bg-blue-100 flex items-center justify-center text-2xl flex-shrink-0">
          {patient.gender === 'erkak' || patient.gender === 'male' ? '👨' : '👩'}
        </div>
        <div>
          <h2 className="font-bold text-gray-900 text-base">{patient.name}</h2>
          <p className="text-xs text-gray-500">
            {patient.age} yosh &bull; {GENDER_LABEL[patient.gender] ?? patient.gender}
          </p>
        </div>
      </div>

      {/* Disease + Difficulty badges */}
      <div className="flex flex-wrap gap-2">
        <span className="inline-block bg-blue-100 text-blue-700 text-xs px-2.5 py-1 rounded-full font-medium">
          {DISEASE_LABEL[patient.disease_type] ?? patient.disease_type}
        </span>
        <span
          className={`inline-block text-xs px-2.5 py-1 rounded-full font-medium ${difficulty.bg} ${difficulty.color}`}
        >
          {difficulty.label}
        </span>
      </div>

      {/* Chief Complaints */}
      <div>
        <h3 className="text-xs font-bold text-gray-500 uppercase tracking-wide mb-2">
          Asosiy shikoyatlar
        </h3>
        <ul className="space-y-1.5">
          {patient.chief_complaints.map((complaint, i) => (
            <li key={i} className="flex items-start gap-2 text-sm text-gray-700">
              <span className="w-1.5 h-1.5 rounded-full bg-blue-400 mt-1.5 flex-shrink-0" />
              {complaint}
            </li>
          ))}
        </ul>
      </div>

      {/* Risk Factors */}
      {patient.risk_factors && patient.risk_factors.length > 0 && (
        <div>
          <h3 className="text-xs font-bold text-gray-500 uppercase tracking-wide mb-2">
            Xavf omillari
          </h3>
          <div className="flex flex-wrap gap-1.5">
            {patient.risk_factors.map((rf, i) => (
              <span
                key={i}
                className="inline-block bg-orange-50 text-orange-700 border border-orange-100 text-xs px-2 py-0.5 rounded-lg"
              >
                {rf}
              </span>
            ))}
          </div>
        </div>
      )}

      {/* Kasallik tarixi (expandable) */}
      <div className="border border-gray-100 rounded-xl overflow-hidden">
        <button
          onClick={() => setHistoryOpen(!historyOpen)}
          className="w-full flex items-center justify-between px-4 py-3 bg-gray-50 hover:bg-gray-100 transition-colors text-left"
        >
          <span className="flex items-center gap-2 text-sm font-medium text-gray-700">
            <span>📋</span>
            Kasallik tarixi (Anamnez)
          </span>
          <svg
            className={`w-4 h-4 text-gray-400 transition-transform ${historyOpen ? 'rotate-180' : ''}`}
            fill="none"
            viewBox="0 0 24 24"
            stroke="currentColor"
          >
            <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M19 9l-7 7-7-7" />
          </svg>
        </button>
        {historyOpen && (
          <div className="px-4 py-3 bg-white text-sm text-gray-700 leading-relaxed border-t border-gray-100">
            {patient.medical_history || "Ma'lumot mavjud emas"}
          </div>
        )}
      </div>
    </div>
  )
}
