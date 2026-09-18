import type { ReactNode } from 'react'

export function ChartCard({
  title,
  subtitle,
  children,
}: {
  title: string
  subtitle?: string
  children: ReactNode
}) {
  return (
    <section className="rounded-xl border border-gray-100 bg-white p-4 shadow-sm">
      <div className="mb-3">
        <h3 className="text-[15px] font-semibold text-[#101936]">{title}</h3>
        {subtitle ? <p className="text-[11px] text-[#64748B]">{subtitle}</p> : null}
      </div>
      <div className="h-[220px]">{children}</div>
    </section>
  )
}
