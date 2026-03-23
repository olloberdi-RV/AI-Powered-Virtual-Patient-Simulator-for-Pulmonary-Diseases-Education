export type DiseaseType =
  | 'pnevmoniya'
  | 'bronxial_astma'
  | 'koah'
  | 'sil'
  | 'opka_saratoni'
  | 'interstitsial'

export type DifficultyLevel = 'boshlangich' | 'orta' | 'yuqori'

/** Vital signs — backend returns Uzbek keys */
export interface VitalSigns {
  tana_harorati?: string
  arterial_bosim?: string
  yurak_urishi?: string
  nafas_soni?: string
  spo2?: string
  [key: string]: unknown
}

/** Physical exam — backend returns Uzbek keys */
export interface PhysicalExam {
  auskultatsiya?: string
  perkussiya?: string
  umumiy_holat?: string
  [key: string]: unknown
}

/** Lab results — backend returns Uzbek keys */
export interface LabResults {
  uqt?: string
  crp?: string
  esr?: string
  abg?: string
  balgam_tahlili?: string
  [key: string]: unknown
}

/** Spirometry — values are strings like "68% (me'yordan past)" */
export interface Spirometry {
  fev1?: string
  fvc?: string
  fev1_fvc?: string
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
