import { lazy, Suspense } from 'react'
import { BrowserRouter, Navigate, Route, Routes } from 'react-router-dom'
import { ToastStack } from './components/ToastStack'
import { AppProvider } from './context/AppContext'
import { DashboardLayout, PublicDashboardLayout } from './layouts/DashboardLayout'
import { PublicLayout } from './layouts/PublicLayout'

const Home = lazy(() => import('./pages/Home'))
const Login = lazy(() => import('./pages/Login'))
const DisasterMap = lazy(() => import('./pages/DisasterMap'))
const ReportEmergency = lazy(() => import('./pages/ReportEmergency'))
const Volunteer = lazy(() => import('./pages/Volunteer'))
const Dashboard = lazy(() => import('./pages/Dashboard'))
const Resources = lazy(() => import('./pages/Resources'))
const Notifications = lazy(() => import('./pages/Notifications'))
const Profile = lazy(() => import('./pages/Profile'))
const About = lazy(() => import('./pages/About'))

function Fallback() {
  return (
    <div className="grid min-h-[40vh] place-items-center text-[13px] text-[#64748B]">Loading RESQ...</div>
  )
}

export default function App() {
  return (
    <AppProvider>
      <BrowserRouter>
        <Suspense fallback={<Fallback />}>
          <Routes>
            <Route path="/login" element={<Login />} />
            <Route element={<PublicLayout />}>
              <Route path="/" element={<Home />} />
              <Route path="/disaster-map" element={<DisasterMap />} />
              <Route path="/volunteer" element={<Volunteer />} />
              <Route path="/about" element={<About />} />
            </Route>
            <Route element={<PublicDashboardLayout />}>
              <Route path="/report-emergency" element={<ReportEmergency />} />
            </Route>
            <Route element={<DashboardLayout />}>
              <Route path="/dashboard" element={<Dashboard />} />
              <Route path="/resources" element={<Resources />} />
              <Route path="/notifications" element={<Notifications />} />
              <Route path="/profile" element={<Profile />} />
            </Route>
            <Route path="*" element={<Navigate to="/" replace />} />
          </Routes>
        </Suspense>
        <ToastStack />
      </BrowserRouter>
    </AppProvider>
  )
}
