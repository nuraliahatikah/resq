import { ClipboardList, HeartHandshake, UserPlus } from 'lucide-react'
import { useMemo, useState, type ReactNode } from 'react'
import { Button } from '../components/Button'
import { DataTable } from '../components/DataTable'
import { useApp } from '../context/AppContext'
import type { VolunteerMission } from '../types'

export default function Volunteer() {
  const { missions, appliedMissionIds, applyMission } = useApp()
  const [tab, setTab] = useState<'available' | 'mine'>('available')

  const rows = useMemo(
    () => (tab === 'available' ? missions : missions.filter((mission) => appliedMissionIds.includes(mission.id))),
    [appliedMissionIds, missions, tab],
  )

  return (
    <div className="mx-auto max-w-[1440px] px-5 py-8 lg:px-8">
      <h1 className="text-[24px] font-semibold text-[#101936]">Volunteer Opportunities</h1>
      <p className="mt-1 text-[13px] text-[#64748B]">Join missions and make a difference</p>

      <div className="mt-6 flex gap-6 border-b border-gray-200 text-[13px] font-medium">
        <button
          type="button"
          className={`pb-2 ${tab === 'available' ? 'border-b-2 border-[#1769E8] text-[#1769E8]' : 'text-[#64748B]'}`}
          onClick={() => setTab('available')}
        >
          Available Missions
        </button>
        <button
          type="button"
          className={`pb-2 ${tab === 'mine' ? 'border-b-2 border-[#1769E8] text-[#1769E8]' : 'text-[#64748B]'}`}
          onClick={() => setTab('mine')}
        >
          My Missions
        </button>
      </div>

      <div className="mt-4 rounded-xl border border-gray-100 bg-white shadow-sm">
        <DataTable
          rows={rows}
          rowKey={(row) => row.id}
          columns={[
            { key: 'location', header: 'Location', render: (row: VolunteerMission) => row.location },
            { key: 'task', header: 'Task', render: (row) => row.task },
            { key: 'date', header: 'Date', render: (row) => row.date },
            {
              key: 'slots',
              header: 'Slots',
              render: (row) => `${row.filled} / ${row.capacity}`,
            },
            {
              key: 'action',
              header: 'Action',
              render: (row) => {
                const applied = appliedMissionIds.includes(row.id)
                return (
                  <Button
                    variant="success"
                    className="h-8 px-3 text-[12px]"
                    disabled={applied}
                    onClick={() => applyMission(row.id)}
                  >
                    {applied ? 'Applied' : 'Apply'}
                  </Button>
                )
              },
            },
          ]}
        />
        {rows.length === 0 ? (
          <p className="px-4 py-8 text-center text-[13px] text-[#64748B]">No missions in this list yet.</p>
        ) : null}
      </div>

      <section className="mt-10">
        <h2 className="mb-6 text-center text-[18px] font-semibold text-[#101936]">How It Works</h2>
        <div className="grid gap-6 md:grid-cols-3">
          <Step icon={<UserPlus className="h-6 w-6" />} title="1. Register" text="Create your volunteer account" />
          <Step icon={<ClipboardList className="h-6 w-6" />} title="2. Choose Mission" text="Select a mission available" />
          <Step icon={<HeartHandshake className="h-6 w-6" />} title="3. Help & Support" text="Make an impact in your community" />
        </div>
      </section>
    </div>
  )
}

function Step({ icon, title, text }: { icon: ReactNode; title: string; text: string }) {
  return (
    <div className="text-center">
      <div className="mx-auto mb-3 grid h-12 w-12 place-items-center rounded-full bg-[#EFF6FF] text-[#1769E8]">{icon}</div>
      <h3 className="text-[14px] font-semibold text-[#101936]">{title}</h3>
      <p className="mt-1 text-[12px] text-[#64748B]">{text}</p>
    </div>
  )
}
