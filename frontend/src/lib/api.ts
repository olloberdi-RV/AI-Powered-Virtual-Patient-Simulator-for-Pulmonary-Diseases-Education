import axios from 'axios'
import type { Patient, ChatMessage, DiagnosisResult, ExaminationResult } from '@/types'

const api = axios.create({
  baseURL: process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000',
  headers: { 'Content-Type': 'application/json' },
})

export async function getPatients(
  diseaseType?: string,
  difficulty?: string,
): Promise<Patient[]> {
  const params: Record<string, string> = {}
  if (diseaseType) params.disease_type = diseaseType
  if (difficulty) params.difficulty = difficulty
  const { data } = await api.get<Patient[]>('/patients', { params })
  return data
}

export async function getPatient(patientId: string): Promise<Patient> {
  const { data } = await api.get<Patient>(`/patients/${patientId}`)
  return data
}

export async function sendChatMessage(
  patientId: string,
  messages: ChatMessage[],
  studentMessage: string,
): Promise<string> {
  const { data } = await api.post<{ response: string }>('/chat', {
    patient_id: patientId,
    messages,
    student_message: studentMessage,
  })
  return data.response
}

export async function requestExamination(
  patientId: string,
  examType: string,
): Promise<ExaminationResult> {
  const { data } = await api.post<ExaminationResult>('/examination', {
    patient_id: patientId,
    exam_type: examType,
  })
  return data
}

export async function evaluateDiagnosis(
  patientId: string,
  primaryDiagnosis: string,
  differentialDiagnoses: string[],
): Promise<DiagnosisResult> {
  const { data } = await api.post<DiagnosisResult>('/diagnosis/evaluate', {
    patient_id: patientId,
    primary_diagnosis: primaryDiagnosis,
    differential_diagnoses: differentialDiagnoses,
  })
  return data
}
