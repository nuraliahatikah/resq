import { useMemo, useState } from 'react'
import { MapPanel } from '../components/MapPanel'
import { RiskLegend } from '../components/RiskLegend'
import { predictions } from '../data/mockData'
import type { MapLayers, PredictionResult } from '../types'

export default function DisasterMap() {
  const [layers, setLayers] = useState<MapLayers>({
    heatmap: true,
    ngos: true,
    shelters: false,
  })
  const [selected, setSelected] = useState<PredictionResult>(predictions[0])
  const mapPredictions = useMemo(() => predictions, [])

  return (
    <div className="relative h-[calc(100vh-64px)] min-h-[560px] bg-[#E8EEF5]">
      <MapPanel
        predictions={mapPredictions}
        layers={layers}
        onSelect={setSelected}
        selectedId={selected.id}
        className="h-full rounded-none"
        zoom={6.6}
      />

      <aside className="absolute top-4 left-4 w-[220px] rounded-xl border border-gray-100 bg-white p-4 shadow-sm">
        <h2 className="text-[13px] font-semibold text-[#101936]">Risk Level</h2>
        <ul className="mt-3 space-y-2 text-[12px] text-[#334155]">
          <li className="flex items-center gap-2">
            <span className="h-2.5 w-2.5 rounded-full bg-[#16A34A]" /> Low Risk
          </li>
          <li className="flex items-center gap-2">
            <span className="h-2.5 w-2.5 rounded-full bg-[#FACC15]" /> Medium Risk
          </li>
          <li className="flex items-center gap-2">
            <span className="h-2.5 w-2.5 rounded-full bg-[#EF4444]" /> High Risk
          </li>
        </ul>

        <h3 className="mt-5 text-[13px] font-semibold text-[#101936]">Map Layers</h3>
        <div className="mt-3 space-y-2 text-[12px] text-[#334155]">
          {(
            [
              ['heatmap', 'Heatmap'],
              ['ngos', 'NGO Locations'],
              ['shelters', 'Shelters'],
            ] as const
          ).map(([key, label]) => (
            <label key={key} className="flex items-center gap-2">
              <input
                type="checkbox"
                checked={layers[key]}
                onChange={(event) => setLayers((current) => ({ ...current, [key]: event.target.checked }))}
              />
              {label}
            </label>
          ))}
        </div>
      </aside>

      <aside className="absolute top-4 right-4 w-[250px] rounded-xl border border-gray-100 bg-white p-4 shadow-sm">
        <p className="text-[11px] text-[#64748B]">Location:</p>
        <p className="text-[14px] font-semibold text-[#101936]">{selected.location}</p>
        <p className="mt-3 text-[11px] text-[#64748B]">Prediction:</p>
        <p className="text-[13px] font-semibold text-[#DC2626]">
          {selected.riskLevel === 'High' ? 'High Flood Risk' : `${selected.riskLevel} Flood Risk`}
        </p>
        <p className="mt-3 text-[11px] text-[#64748B]">Probability:</p>
        <p className="text-[13px] font-semibold">{Math.round(selected.probability * 100)}%</p>
        <p className="mt-3 text-[11px] text-[#64748B]">Expected Date:</p>
        <p className="text-[13px] font-medium">{selected.expectedDate}</p>
        <p className="mt-3 text-[11px] text-[#64748B]">Recommended Resources:</p>
        <ul className="mt-1 space-y-1 text-[12px] text-[#334155]">
          <li>• {selected.recommendedResources.boats} Boats</li>
          <li>• {selected.recommendedResources.foodPacks} Food Packs</li>
          <li>• {selected.recommendedResources.volunteers} Volunteers</li>
        </ul>
      </aside>

      <div className="absolute bottom-4 left-1/2 hidden -translate-x-1/2 rounded-full border border-gray-100 bg-white px-5 py-2 shadow-sm md:block">
        <RiskLegend />
      </div>
    </div>
  )
}
