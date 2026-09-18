import { useState, type FormEvent } from 'react'
import { Button } from '../components/Button'
import { OrgBadge } from '../components/OrgBadge'
import { useApp } from '../context/AppContext'

export default function Profile() {
  const { profile, updateProfile, changePassword, showToast } = useApp()
  const [editing, setEditing] = useState(false)
  const [form, setForm] = useState(profile)
  const [currentPassword, setCurrentPassword] = useState('')
  const [nextPassword, setNextPassword] = useState('')
  const [confirmPassword, setConfirmPassword] = useState('')
  const [passwordError, setPasswordError] = useState('')

  function saveProfile() {
    if (!form.fullName.trim() || !form.email.includes('@') || !form.phone.trim()) {
      showToast('Please complete a valid name, email and phone number.', 'error')
      return
    }
    updateProfile(form)
    setEditing(false)
  }

  function onPassword(event: FormEvent) {
    event.preventDefault()
    if (nextPassword !== confirmPassword) {
      setPasswordError('New password and confirmation do not match.')
      return
    }
    const result = changePassword(currentPassword, nextPassword)
    if (!result.ok) {
      setPasswordError(result.message)
      return
    }
    setPasswordError('')
    setCurrentPassword('')
    setNextPassword('')
    setConfirmPassword('')
  }

  return (
    <div className="flex-1 px-5 py-6 lg:px-8">
      <OrgBadge />
      <h1 className="text-[22px] font-semibold text-[#101936]">My Profile</h1>
      <p className="mb-5 text-[13px] text-[#64748B]">Manage your account information</p>

      <div className="rounded-xl border border-gray-100 bg-white p-6 shadow-sm">
        <div className="grid gap-8 lg:grid-cols-[1.1fr_0.9fr]">
          <div>
            <div className="mb-5 flex items-center gap-4">
              <div className="grid h-20 w-20 place-items-center rounded-full bg-[#DBEAFE] text-xl font-bold text-[#1769E8]">
                {profile.fullName
                  .split(' ')
                  .slice(0, 2)
                  .map((part) => part[0])
                  .join('')}
              </div>
              <Button variant="secondary" onClick={() => (editing ? saveProfile() : setEditing(true))}>
                {editing ? 'Save Profile' : 'Edit Profile'}
              </Button>
            </div>
            <dl className="grid gap-4 sm:grid-cols-2">
              <Field
                label="Full Name"
                value={form.fullName}
                editing={editing}
                onChange={(value) => setForm((current) => ({ ...current, fullName: value }))}
              />
              <Field
                label="Email"
                value={form.email}
                editing={editing}
                onChange={(value) => setForm((current) => ({ ...current, email: value }))}
              />
              <Field
                label="Organization"
                value={form.organization}
                editing={editing}
                onChange={(value) => setForm((current) => ({ ...current, organization: value }))}
              />
              <Field
                label="Phone Number"
                value={form.phone}
                editing={editing}
                onChange={(value) => setForm((current) => ({ ...current, phone: value }))}
              />
              <Field label="Role" value={form.roleLabel} editing={false} onChange={() => undefined} />
            </dl>
          </div>

          <form onSubmit={onPassword} className="rounded-xl border border-gray-100 bg-[#F8FAFC] p-4">
            <h2 className="mb-4 text-[15px] font-semibold text-[#101936]">Change Password</h2>
            <label className="mb-3 block text-[12px] font-medium text-[#334155]">
              Current Password
              <input
                type="password"
                value={currentPassword}
                onChange={(event) => setCurrentPassword(event.target.value)}
                className="mt-1.5 w-full rounded-md border border-[#E5E7EB] bg-white px-3 py-2 text-[13px]"
                placeholder="Enter current password"
              />
            </label>
            <label className="mb-3 block text-[12px] font-medium text-[#334155]">
              New Password
              <input
                type="password"
                value={nextPassword}
                onChange={(event) => setNextPassword(event.target.value)}
                className="mt-1.5 w-full rounded-md border border-[#E5E7EB] bg-white px-3 py-2 text-[13px]"
                placeholder="Enter new password"
              />
            </label>
            <label className="mb-3 block text-[12px] font-medium text-[#334155]">
              Confirm New Password
              <input
                type="password"
                value={confirmPassword}
                onChange={(event) => setConfirmPassword(event.target.value)}
                className="mt-1.5 w-full rounded-md border border-[#E5E7EB] bg-white px-3 py-2 text-[13px]"
                placeholder="Confirm new password"
              />
            </label>
            {passwordError ? <p className="mb-3 text-[12px] text-[#DC2626]">{passwordError}</p> : null}
            <Button type="submit">Update Password</Button>
          </form>
        </div>
      </div>
    </div>
  )
}

function Field({
  label,
  value,
  editing,
  onChange,
}: {
  label: string
  value: string
  editing: boolean
  onChange: (value: string) => void
}) {
  return (
    <div>
      <p className="text-[11px] text-[#64748B]">{label}</p>
      {editing ? (
        <input
          value={value}
          onChange={(event) => onChange(event.target.value)}
          className="mt-1 w-full rounded-md border border-[#E5E7EB] px-3 py-2 text-[13px]"
          aria-label={label}
        />
      ) : (
        <p className="mt-1 text-[13px] font-medium text-[#101936]">{value}</p>
      )}
    </div>
  )
}
