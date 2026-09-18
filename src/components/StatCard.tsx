import type { ReactNode } from 'react'

interface StatCardProps {
  icon: ReactNode
  value: string | number
  label: string
  hint?: string
  iconClassName?: string
}

export function StatCard({ icon, value, label, hint, iconClassName = 'bg-red-50 text-[#EF4444]' }: StatCardProps) {
  return (
    <div className="flex items-center gap-4 rounded-xl border border-gray-100 bg-white px-5 py-4 shadow-sm">
      <div className={`grid h-11 w-11 shrink-0 place-items-center rounded-full ${iconClassName}`}>{icon}</div>
      <div>
        <p className="text-[26px] leading-none font-bold text-[#101936]">{value}</p>
        <p className="mt-1 text-[13px] font-medium text-[#101936]">{label}</p>
        {hint ? <p className="text-[11px] text-[#64748B]">{hint}</p> : null}
      </div>
    </div>
  )
}
