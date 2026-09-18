import { ChevronDown } from 'lucide-react'
import { Link } from 'react-router-dom'
import { useApp } from '../context/AppContext'

export function OrgBadge() {
  const { profile } = useApp()
  return (
    <div className="mb-4 hidden justify-end lg:flex">
      <Link
        to="/profile"
        className="flex items-center gap-2 rounded-full border border-gray-100 bg-white px-2.5 py-1 text-[12px] font-medium text-[#101936] shadow-sm"
      >
        <span className="grid h-7 w-7 place-items-center overflow-hidden rounded-full bg-[#DBEAFE] text-[11px] font-bold text-[#1769E8]">
          {profile.fullName
            .split(' ')
            .slice(0, 2)
            .map((part) => part[0])
            .join('')}
        </span>
        {profile.organization}
        <ChevronDown className="h-3.5 w-3.5 text-[#64748B]" />
      </Link>
    </div>
  )
}
