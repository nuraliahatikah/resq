export function Logo({ compact = false }: { compact?: boolean }) {
  return (
    <div className="flex items-center gap-2">
      <span
        className={`${compact ? 'h-7 w-7' : 'h-8 w-8'} grid place-items-center rounded-md bg-[#EF4444] text-white shadow-sm`}
        aria-hidden
      >
        <svg viewBox="0 0 24 24" className={compact ? 'h-4 w-4' : 'h-4.5 w-4.5 h-[18px] w-[18px]'} fill="currentColor">
          <rect x="10" y="4" width="4" height="16" rx="1" />
          <rect x="4" y="10" width="16" height="4" rx="1" />
        </svg>
      </span>
      <span className={`${compact ? 'text-[17px]' : 'text-[20px]'} font-bold tracking-tight text-[#0B1B3F]`}>
        RESQ
      </span>
    </div>
  )
}

export function LogoOnDark() {
  return (
    <div className="flex items-center gap-2 px-1">
      <span className="grid h-8 w-8 place-items-center rounded-md bg-[#EF4444] text-white" aria-hidden>
        <svg viewBox="0 0 24 24" className="h-[18px] w-[18px]" fill="currentColor">
          <rect x="10" y="4" width="4" height="16" rx="1" />
          <rect x="4" y="10" width="16" height="4" rx="1" />
        </svg>
      </span>
      <span className="text-[20px] font-bold tracking-tight text-white">RESQ</span>
    </div>
  )
}
