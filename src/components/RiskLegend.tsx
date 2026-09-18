const items = [
  { label: 'High Risk', color: '#EF4444' },
  { label: 'Medium Risk', color: '#F59E0B' },
  { label: 'Low Risk', color: '#16A34A' },
  { label: 'Shelter', color: '#2563EB' },
  { label: 'NGO', color: '#7C3AED' },
]

export function RiskLegend({ compact = false }: { compact?: boolean }) {
  return (
    <ul className={`flex flex-wrap items-center ${compact ? 'gap-3' : 'gap-5'}`}>
      {items.map((item) => (
        <li key={item.label} className="flex items-center gap-1.5 text-[11px] text-[#334155]">
          <span className="h-2.5 w-2.5 rounded-full" style={{ background: item.color }} />
          {item.label}
        </li>
      ))}
    </ul>
  )
}
