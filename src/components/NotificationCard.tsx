import { Bell, CheckCircle2, ShieldAlert } from 'lucide-react'
import type { AppNotification } from '../types'

const iconMap = {
  alert: { Icon: ShieldAlert, className: 'bg-[#FEE2E2] text-[#DC2626]' },
  report: { Icon: Bell, className: 'bg-[#DBEAFE] text-[#1769E8]' },
  resource: { Icon: CheckCircle2, className: 'bg-[#DCFCE7] text-[#16A34A]' },
}

export function NotificationCard({
  item,
  active,
  onClick,
}: {
  item: AppNotification
  active?: boolean
  onClick: () => void
}) {
  const { Icon, className } = iconMap[item.kind]

  return (
    <button
      type="button"
      onClick={onClick}
      className={`flex w-full items-start gap-3 rounded-xl border px-3.5 py-3 text-left transition-all duration-200 ${
        active ? 'border-[#1769E8] bg-blue-50' : 'border-gray-100 bg-white hover:border-slate-200'
      }`}
    >
      <span className={`grid h-9 w-9 shrink-0 place-items-center rounded-full ${className}`}>
        <Icon className="h-4 w-4" />
      </span>
      <span className="min-w-0 flex-1">
        <span className="flex items-center justify-between gap-2">
          <span className="text-[13px] font-semibold text-[#101936]">{item.title}</span>
          {item.unread ? <span className="h-2 w-2 rounded-full bg-[#1769E8]" /> : null}
        </span>
        <span className="mt-0.5 block text-[12px] text-[#64748B]">{item.meta ?? item.location}</span>
        <span className="mt-0.5 block text-[11px] text-[#94A3B8]">{item.datetimeLabel}</span>
      </span>
    </button>
  )
}
