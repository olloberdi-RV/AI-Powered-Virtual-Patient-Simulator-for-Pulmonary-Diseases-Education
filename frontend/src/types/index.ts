export type DiseaseType =
  | 'pnevmoniya'
  | 'bronxial_astma'
  | 'koah'
  | 'sil'
  | 'opka_saratoni'
  | 'interstitsial'

export type DifficultyLevel = 'boshlangich' | 'orta' | 'yuqori'

export interface VitalSigns {
  temperature?: number
  blood_pressure?: string
  heart_rate?: number
  respiratory_rate?: number
  spo2?: number
  [key: string]: unknown
}

export interface PhysicalExam {
  auscultation?: string
  percussion?: string
  inspection?: string
  palpation?: string
  [key: string]: unknown
}

export interface LabResults {
  cbc?: {
    wbc?: number
    rbc?: number
    hemoglobin?: number
    hematocrit?: number
    platelets?: number
    [key: string]: unknown
  }
  crp?: number
  esr?: number
  abg?: {
    ph?: number
    pao2?: number
    paco2?: number
    hco3?: number
    sao2?: number
    [key: string]: unknown
  }
  sputum?: string
  [key: string]: unknown
}

export interface Spirometry {
  fev1?: number
  fvc?: number
  fev1_fvc_ratio?: number
  fev1_percent_predicted?: number
  fvc_percent_predicted?: number
  interpretation?: string
  [key: string]: unknown
}

export interface Patient {
  id: string
  name: string
  age: number
  gender: string
  disease_type: DiseaseType
  difficulty: DifficultyLevel
  chief_complaints: string[]
  medical_history: string
  risk_factors: string[]
  physical_exam: PhysicalExam
  vital_signs: VitalSigns
  lab_results: LabResults
  imaging_description: string
  spirometry?: Spirometry
}

export interface ChatMessage {
  role: 'user' | 'assistant'
  content: string
}

export interface DiagnosisResult {
  accuracy_score: number
  is_correct: boolean
  correct_diagnosis: string
  explanation: string
  error_analysis: string
  clinical_thinking_score: number
  feedback: {
    pathogenesis: string
    diagnostic_criteria: string
    references: string[]
  }
}

export interface ExaminationResult {
  exam_type: string
  patient_id: string
  result: VitalSigns | PhysicalExam | LabResults | Spirometry | string
}
