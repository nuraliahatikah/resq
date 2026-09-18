import { Outlet } from 'react-router-dom'
import { Navbar } from '../components/Navbar'

export function PublicLayout() {
  return (
    <div className="min-h-screen bg-[#F5F7FA]">
      <Navbar />
      <Outlet />
    </div>
  )
}
