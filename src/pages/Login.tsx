
import { Eye, EyeOff } from 'lucide-react'
import { useState, type FormEvent } from 'react'
import { useNavigate } from 'react-router-dom'
import { Logo } from '../components/Logo'
import { useApp } from '../context/AppContext'
import type { UserRole } from '../types'

export default function Login() {
  const navigate = useNavigate()
  const { login } = useApp()

  const [role, setRole] = useState<UserRole>('volunteer')
  const [email, setEmail] = useState('')
  const [password, setPassword] = useState('')
  const [showPassword, setShowPassword] = useState(false)
  const [remember, setRemember] = useState(true)
  const [error, setError] = useState('')
  const [loading, setLoading] = useState(false)

  async function onSubmit(event: FormEvent) {
    event.preventDefault()
    setError('')

    if (!email.trim() || !password.trim()) {
      setError('Email and password are required.')
      return
    }

    if (!email.includes('@')) {
      setError('Please enter a valid email address.')
      return
    }

    if (password.length < 6) {
      setError('Password must be at least 6 characters.')
      return
    }

    setLoading(true)

    await new Promise((resolve) => setTimeout(resolve, 700))

    login(email.trim(), role)

    setLoading(false)

    navigate(role === 'ngo' ? '/dashboard' : '/volunteer')
  }

  return (
    <div className="relative flex min-h-screen items-center justify-center overflow-hidden bg-[#F5F8FC] px-4 py-10">
      <div className="pointer-events-none absolute inset-x-0 bottom-0 h-40 bg-[radial-gradient(circle_at_20%_120%,#bfdbfe_0,transparent_40%),radial-gradient(circle_at_80%_120%,#93c5fd_0,transparent_45%)]" />

      <div className="relative w-full max-w-[420px] overflow-hidden rounded-2xl border border-gray-100 bg-white px-8 pt-8 pb-10 shadow-sm">
        <div className="mb-5 flex justify-center">
          <Logo />
        </div>

        <h1 className="text-center text-[24px] font-bold text-[#0B1B3F]">
          Welcome Back!
        </h1>

        <p className="mt-1 text-center text-[13px] text-[#64748B]">
          Login to continue to RESQ
        </p>

        <div className="mt-6 grid grid-cols-2 text-center text-[13px] font-medium">
          <button
            type="button"
            onClick={() => setRole('volunteer')}
            className={`border-b-2 pb-2 ${
              role === 'volunteer'
                ? 'border-[#1769E8] text-[#1769E8]'
                : 'border-gray-200 text-[#64748B]'
            }`}
          >
            Public / Volunteer
          </button>

          <button
            type="button"
            onClick={() => setRole('ngo')}
            className={`border-b-2 pb-2 ${
              role === 'ngo'
                ? 'border-[#1769E8] text-[#1769E8]'
                : 'border-gray-200 text-[#64748B]'
            }`}
          >
            NGO / Admin
          </button>
        </div>

        <form className="mt-6 space-y-4" onSubmit={onSubmit} noValidate>
          <label className="block text-[12px] font-medium text-[#334155]">
            Email Address

            <input
              value={email}
              onChange={(event) => setEmail(event.target.value)}
              type="email"
              placeholder="Enter your email"
              className="mt-1.5 w-full rounded-md border border-[#E5E7EB] px-3 py-2.5 text-[13px] placeholder:text-[#94A3B8] focus:border-[#1769E8]"
            />
          </label>

          <label className="block text-[12px] font-medium text-[#334155]">
            Password

            <span className="relative mt-1.5 block">
              <input
                value={password}
                onChange={(event) => setPassword(event.target.value)}
                type={showPassword ? 'text' : 'password'}
                placeholder="Enter your password"
                className="w-full rounded-md border border-[#E5E7EB] px-3 py-2.5 pr-10 text-[13px] placeholder:text-[#94A3B8] focus:border-[#1769E8]"
              />

              <button
                type="button"
                className="absolute top-1/2 right-3 -translate-y-1/2 text-[#64748B]"
                onClick={() => setShowPassword((value) => !value)}
                aria-label={showPassword ? 'Hide password' : 'Show password'}
              >
                {showPassword ? (
                  <EyeOff className="h-4 w-4" />
                ) : (
                  <Eye className="h-4 w-4" />
                )}
              </button>
            </span>
          </label>

          <div className="flex items-center justify-between text-[12px]">
            <label className="flex items-center gap-2 text-[#475569]">
              <input
                type="checkbox"
                checked={remember}
                onChange={(event) => setRemember(event.target.checked)}
                className="rounded border-gray-300 text-[#1769E8]"
              />
              Remember me
            </label>

            <button
              type="button"
              className="text-[#1769E8]"
              onClick={() =>
                setError(
                  'Please contact your NGO administrator to reset your password.'
                )
              }
            >
              Forgot Password?
            </button>
          </div>

          {error ? (
            <p className="text-[12px] text-[#DC2626]">{error}</p>
          ) : null}

          <button
            type="submit"
            disabled={loading}
            className="w-full rounded-md bg-[#1769E8] py-2.5 text-[14px] font-medium text-white transition-all duration-200 hover:bg-[#0D6EFD] disabled:opacity-70"
          >
            {loading ? 'Signing in...' : 'Login'}
          </button>
        </form>

        <p className="mt-5 text-center text-[12px] text-[#64748B]">
          Don&apos;t have an account?{' '}

          <button
            type="button"
            className="font-medium text-[#1769E8]"
            onClick={() =>
              setError(
                'Use any valid email and a 6+ character password to create a demo session.'
              )
            }
          >
            Register here
          </button>
        </p>

        <div className="pointer-events-none absolute inset-x-0 bottom-0 h-16 bg-[radial-gradient(ellipse_at_bottom,#dbeafe,transparent_70%)]" />
      </div>
    </div>
  )
}
