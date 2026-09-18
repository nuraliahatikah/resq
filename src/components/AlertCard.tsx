import { AlertTriangle } from 'lucide-react'
import type { AlertItem } from '../types'

const tone: Record<AlertItem['riskLevel'], string> = {
  High: 'bg-[#FEE2E2] text-[#DC2626]',
  Medium: 'bg-[#FEF3C7] text-[#D97706]',
  Low: 'bg-[#DCFCE7] text-[#16A34A]',
  Warning: 'bg-[#FEF3C7] text-[#D97706]',
}

export function AlertCard({ alert }: { alert: AlertItem }) {
  return (
    <article className={`rounded-xl px-3.5 py-3 ${tone[alert.riskLevel]}`}>
      <div className="flex items-start gap-2.5">
        <AlertTriangle className="mt-0.5 h-4 w-4 shrink-0" aria-hidden />
        <div>
          <h3 className="text-[13px] font-semibold">{alert.title}</h3>
          <p className="text-[12px] opacity-90">{alert.location}</p>
          <p className="mt-0.5 text-[11px] opacity-80">{alert.datetime}</p>
        </div>
      </div>
    </article>
  )
}
