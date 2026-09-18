import type { ReactNode } from 'react'

export type RiskLevel = 'Low' | 'Medium' | 'High'
export type UserRole = 'volunteer' | 'ngo'
export type DisasterType = 'Flood' | 'Flash Flood' | 'Landslide' | 'Storm' | 'Other'
export type NotificationKind = 'alert' | 'report' | 'resource'

export interface RecommendedResources {
  boats: number
  foodPacks: number
  volunteers: number
}

export interface PredictionResult {
  id: string
  location: string
  latitude: number
  longitude: number
  riskLevel: RiskLevel
  probability: number
  expectedDate: string
  recommendedResources: RecommendedResources
}

export interface AlertItem {
  id: string
  title: string
  location: string
  datetime: string
  riskLevel: RiskLevel | 'Warning'
}

export interface MarkerPlace {
  id: string
  name: string
  type: 'ngo' | 'shelter'
  latitude: number
  longitude: number
  state: string
}

export interface VolunteerMission {
  id: string
  location: string
  task: string
  date: string
  filled: number
  capacity: number
}

export interface InventoryItem {
  id: string
  item: string
  available: number
  inUse: number
  reserved: number
  total: number
}

export interface EmergencyReport {
  id: string
  fullName: string
  phone: string
  location: string
  disasterType: DisasterType
  description: string
  latitude: number
  longitude: number
  createdAt: string
  status: 'New' | 'In Review' | 'Resolved'
}

export interface AppNotification {
  id: string
  kind: NotificationKind
  title: string
  location: string
  date: string
  time: string
  datetimeLabel: string
  description: string
  unread: boolean
  meta?: string
}

export interface UserProfile {
  fullName: string
  email: string
  organization: string
  phone: string
  roleLabel: string
  role: UserRole
}

export interface ResourceRequest {
  id: string
  item: string
  quantity: number
  notes: string
  createdAt: string
}

export interface StatMetric {
  label: string
  value: number
  hint: string
  icon: ReactNode
  tone: 'red' | 'blue' | 'green' | 'amber'
}

export interface MapLayers {
  heatmap: boolean
  ngos: boolean
  shelters: boolean
}
