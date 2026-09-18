import { predictions } from '../data/mockData'
import type { PredictionResult, RiskLevel } from '../types'

function delay(ms = 180) {
  return new Promise((resolve) => setTimeout(resolve, ms))
}

export async function getPredictions(): Promise<PredictionResult[]> {
  await delay()
  return predictions
}

export async function getPredictionById(id: string): Promise<PredictionResult | null> {
  await delay()
  return predictions.find((item) => item.id === id) ?? null
}

export async function getNearestPrediction(
  latitude: number,
  longitude: number,
): Promise<PredictionResult | null> {
  await delay()
  if (predictions.length === 0) return null

  const nearest = predictions.reduce((best, current) => {
    const bestDist = haversine(latitude, longitude, best.latitude, best.longitude)
    const currentDist = haversine(latitude, longitude, current.latitude, current.longitude)
    return currentDist < bestDist ? current : best
  })

  return nearest
}

export function riskColor(level: RiskLevel | 'Warning'): string {
  if (level === 'High' || level === 'Warning') return '#EF4444'
  if (level === 'Medium') return '#F59E0B'
  return '#16A34A'
}

function haversine(lat1: number, lon1: number, lat2: number, lon2: number) {
  const toRad = (value: number) => (value * Math.PI) / 180
  const dLat = toRad(lat2 - lat1)
  const dLon = toRad(lon2 - lon1)
  const a =
    Math.sin(dLat / 2) ** 2 +
    Math.cos(toRad(lat1)) * Math.cos(toRad(lat2)) * Math.sin(dLon / 2) ** 2
  return 2 * 6371 * Math.asin(Math.sqrt(a))
}
