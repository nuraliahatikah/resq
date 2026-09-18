import { useNavigate } from 'react-router-dom'
import { Button } from '../components/Button'
import { NotificationCard } from '../components/NotificationCard'
import { OrgBadge } from '../components/OrgBadge'
import { useApp } from '../context/AppContext'

export default function Notifications() {
  const navigate = useNavigate()
  const { notifications, selectedNotificationId, selectNotification } = useApp()
  const selected = notifications.find((item) => item.id === selectedNotificationId) ?? notifications[0]

  return (
    <div className="flex-1 px-5 py-6 lg:px-8">
      <OrgBadge />
      <h1 className="text-[22px] font-semibold text-[#101936]">Notifications</h1>
      <p className="mb-5 text-[13px] text-[#64748B]">Stay updated with the latest alerts and messages</p>

      <div className="grid gap-5 lg:grid-cols-[1.1fr_0.9fr]">
        <div className="space-y-3">
          {notifications.map((item) => (
            <NotificationCard
              key={item.id}
              item={item}
              active={item.id === selected?.id}
              onClick={() => selectNotification(item.id)}
            />
          ))}
        </div>

        {selected ? (
          <aside className="h-fit rounded-xl border border-gray-100 bg-white p-5 shadow-sm">
            <div className="flex items-start justify-between gap-3">
              <h2 className="text-[16px] font-semibold text-[#101936]">{selected.title}</h2>
              {selected.kind === 'alert' ? (
                <span className="rounded-full bg-[#FEE2E2] px-2.5 py-1 text-[11px] font-semibold text-[#DC2626]">
                  High Risk
                </span>
              ) : null}
            </div>
            <dl className="mt-4 space-y-2 text-[13px]">
              <div>
                <dt className="text-[11px] text-[#64748B]">Location</dt>
                <dd className="font-medium">{selected.location}</dd>
              </div>
              <div>
                <dt className="text-[11px] text-[#64748B]">Date</dt>
                <dd>{selected.date}</dd>
              </div>
              <div>
                <dt className="text-[11px] text-[#64748B]">Time</dt>
                <dd>{selected.time}</dd>
              </div>
              <div>
                <dt className="text-[11px] text-[#64748B]">Description</dt>
                <dd className="mt-1 leading-5 text-[#475569]">{selected.description}</dd>
              </div>
            </dl>
            <Button className="mt-5" onClick={() => navigate('/disaster-map')}>
              View on Map
            </Button>
          </aside>
        ) : null}
      </div>
    </div>
  )
}
