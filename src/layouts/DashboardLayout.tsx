import { Menu } from 'lucide-react'
import { useState } from 'react'
import { Outlet } from 'react-router-dom'
import { Sidebar } from '../components/Sidebar'
import { useApp } from '../context/AppContext'

export function DashboardLayout({ variant = 'ngo' }: { variant?: 'ngo' | 'public' }) {
  const [open, setOpen] = useState(false)
  const { profile } = useApp()

  return (
    <div className="flex min-h-screen bg-[#F5F7FA]">
      <div className="hidden lg:block">
        <div className="sticky top-0 h-screen">
          <Sidebar variant={variant} />
        </div>
      </div>

      {open ? (
        <div className="fixed inset-0 z-50 lg:hidden">
          <button
            type="button"
            className="absolute inset-0 bg-[#0B1B3F]/40"
            aria-label="Close sidebar"
            onClick={() => setOpen(false)}
          />
          <div className="relative h-full w-[232px]">
            <Sidebar variant={variant} onNavigate={() => setOpen(false)} />
          </div>
        </div>
      ) : null}

      <div className="flex min-w-0 flex-1 flex-col">
        <div className="flex items-center justify-between border-b border-gray-100 bg-white px-4 py-3 lg:hidden">
          <button
            type="button"
            onClick={() => setOpen(true)}
            className="rounded-md p-2 text-[#0B1B3F]"
            aria-label="Open sidebar"
          >
            <Menu className="h-5 w-5" />
          </button>
          <p className="text-[13px] font-medium text-[#101936]">{profile.organization}</p>
        </div>
        <Outlet />
      </div>
    </div>
  )
}

export function PublicDashboardLayout() {
  return <DashboardLayout variant="public" />
}
