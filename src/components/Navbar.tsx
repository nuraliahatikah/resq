import { Menu, X } from 'lucide-react'
import { useState } from 'react'
import { NavLink } from 'react-router-dom'
import { Logo } from './Logo'

const links = [
  { to: '/', label: 'Home' },
  { to: '/disaster-map', label: 'Disaster Map' },
  { to: '/report-emergency', label: 'Report Emergency' },
  { to: '/volunteer', label: 'Volunteer' },
  { to: '/about', label: 'About Us' },
]

export function Navbar() {
  const [open, setOpen] = useState(false)

  return (
    <header className="sticky top-0 z-40 border-b border-gray-100 bg-white/95 backdrop-blur-sm">
      <div className="mx-auto flex h-16 max-w-[1440px] items-center justify-between px-5 lg:px-8">
        <NavLink to="/" aria-label="RESQ home">
          <Logo />
        </NavLink>

        <nav className="hidden items-center gap-7 text-[12.5px] font-medium text-[#475569] md:flex">
          {links.map((link) => (
            <NavLink
              key={link.to}
              to={link.to}
              end={link.to === '/'}
              className={({ isActive }) =>
                `transition-all duration-200 hover:text-[#1769E8] ${isActive ? 'text-[#1769E8]' : ''}`
              }
            >
              {link.label}
            </NavLink>
          ))}
          <NavLink
            to="/login"
            className="rounded-md bg-[#1769E8] px-4 py-1.5 text-[12.5px] font-medium text-white transition-all duration-200 hover:bg-[#0D6EFD]"
          >
            Login
          </NavLink>
        </nav>

        <button
          type="button"
          className="rounded-md p-2 text-[#0B1B3F] md:hidden"
          onClick={() => setOpen((value) => !value)}
          aria-label={open ? 'Close menu' : 'Open menu'}
        >
          {open ? <X className="h-5 w-5" /> : <Menu className="h-5 w-5" />}
        </button>
      </div>

      {open ? (
        <nav className="space-y-1 border-t border-gray-100 bg-white px-5 py-3 md:hidden">
          {links.map((link) => (
            <NavLink
              key={link.to}
              to={link.to}
              onClick={() => setOpen(false)}
              className="block rounded-md px-3 py-2 text-sm text-[#334155] hover:bg-slate-50"
            >
              {link.label}
            </NavLink>
          ))}
          <NavLink
            to="/login"
            onClick={() => setOpen(false)}
            className="mt-2 block rounded-md bg-[#1769E8] px-3 py-2 text-center text-sm text-white"
          >
            Login
          </NavLink>
        </nav>
      ) : null}
    </header>
  )
}
