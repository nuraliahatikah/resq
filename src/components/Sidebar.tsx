
import {
  Bell,
  FileText,
  Home,
  Info,
  LayoutDashboard,
  LogOut,
  Map,
  Package,
  Settings,
  Users,
} from 'lucide-react'
import { NavLink } from 'react-router-dom'
import { useApp } from '../context/AppContext'
import { LogoOnDark } from './Logo'

interface SidebarProps {
  variant: 'ngo' | 'public'
  onNavigate?: () => void
}

const ngoLinks = [
  { to: '/dashboard', label: 'Dashboard', icon: LayoutDashboard },
  { to: '/notifications', label: 'Reports', icon: FileText },
  { to: '/disaster-map', label: 'Prediction Map', icon: Map },
  { to: '/resources', label: 'Stocks', icon: Package },
  { to: '/volunteer', label: 'Volunteers', icon: Users },
  { to: '/notifications', label: 'Messages', icon: Bell },
  { to: '/profile', label: 'Settings', icon: Settings },
]

const publicLinks = [
  { to: '/', label: 'Home', icon: Home },
  { to: '/disaster-map', label: 'Disaster Map', icon: Map },
  { to: '/report-emergency', label: 'Report Emergency', icon: FileText },
  { to: '/volunteer', label: 'Volunteer', icon: Users },
  { to: '/notifications', label: 'Alerts', icon: Bell },
  { to: '/about', label: 'About Us', icon: Info },
]

export function Sidebar({ variant, onNavigate }: SidebarProps) {
  const { logout } = useApp()
  const links = variant === 'ngo' ? ngoLinks : publicLinks

  return (
    <aside className="flex h-full w-[232px] flex-col bg-[#0B1B3F] px-4 py-5 text-white">
      <div className="mb-8 px-2">
        <LogoOnDark />
      </div>

      <nav className="flex flex-1 flex-col gap-1">
        {links.map((link) => {
          const Icon = link.icon

          return (
            <NavLink
              key={link.label}
              to={link.to}
              end={link.to === '/'}
              onClick={onNavigate}
              className={({ isActive }) => {
                const active = link.label === 'Messages' ? false : isActive

                return `flex items-center gap-3 rounded-lg px-3 py-2.5 text-[13px] transition-all duration-200 ${
                  active
                    ? 'bg-[#1769E8] text-white'
                    : 'text-slate-300 hover:bg-white/10'
                }`
              }}
            >
              <Icon className="h-4 w-4" />
              {link.label}
            </NavLink>
          )
        })}
      </nav>

      <NavLink
        to="/login"
        onClick={() => {
          logout()
          onNavigate?.()
        }}
        className="mt-4 flex items-center gap-3 rounded-lg px-3 py-2.5 text-[13px] text-slate-300 hover:bg-white/10"
      >
        <LogOut className="h-4 w-4" />
        Logout
      </NavLink>
    </aside>
  )
}
