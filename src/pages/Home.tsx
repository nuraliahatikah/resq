import { Droplets, HeartHandshake, ShieldAlert, Users } from 'lucide-react'
import { useMemo, useState } from 'react'
import { Link, useNavigate } from 'react-router-dom'
import { AlertCard } from '../components/AlertCard'
import { MapPanel } from '../components/MapPanel'
import { StatCard } from '../components/StatCard'
import { latestAlerts, predictions } from '../data/mockData'
import type { MapLayers } from '../types'

export default function Home() {
  const navigate = useNavigate()
  const [layers] = useState<MapLayers>({ heatmap: true, ngos: true, shelters: false })
  const mapPredictions = useMemo(() => predictions, [])

  return (
    <div className="mx-auto max-w-[1440px] px-5 pb-12 lg:px-8">
      <section className="grid items-center gap-8 py-8 lg:grid-cols-[1.05fr_1fr] lg:py-10">
        <div>
          <h1 className="text-[40px] leading-[1.12] font-bold tracking-tight text-[#0B1B3F] md:text-[46px]">
            Helping NGOs
            <br />
            Respond Faster
            <br />
            with AI
          </h1>
          <p className="mt-4 max-w-md text-[14px] leading-6 text-[#64748B]">
            Real-time prediction. Smarter decisions.
            <br />
            Stronger communities.
          </p>
          <button
            type="button"
            onClick={() => navigate('/disaster-map')}
            className="mt-6 rounded-md bg-[#1769E8] px-5 py-2.5 text-[13px] font-medium text-white transition-all duration-200 hover:bg-[#0D6EFD]"
          >
            Get Started
          </button>
        </div>
        <div className="overflow-hidden rounded-2xl shadow-sm">
          <img
            src="/hero-flood.jpg"
            alt="Emergency responders assisting communities during flooding in Malaysia"
            className="h-[280px] w-full object-cover md:h-[320px]"
          />
        </div>
      </section>

      <section>
        <h2 className="mb-4 text-[20px] font-semibold text-[#101936]">Live Flood Risk Map</h2>
        <div className="grid gap-5 lg:grid-cols-[1.6fr_0.9fr]">
          <div className="relative h-[340px] overflow-hidden rounded-xl border border-gray-100 bg-white shadow-sm">
            <MapPanel predictions={mapPredictions} layers={layers} className="h-full rounded-none" zoom={6.2} />
            <div className="absolute bottom-3 left-3 rounded-lg bg-white/95 px-3 py-2 shadow-sm">
              <p className="mb-1.5 text-[11px] font-semibold text-[#101936]">Risk Level</p>
              <div className="flex gap-3 text-[11px] text-[#475569]">
                <span className="flex items-center gap-1">
                  <span className="h-2.5 w-2.5 rounded-full bg-[#16A34A]" /> Low
                </span>
                <span className="flex items-center gap-1">
                  <span className="h-2.5 w-2.5 rounded-full bg-[#FACC15]" /> Medium
                </span>
                <span className="flex items-center gap-1">
                  <span className="h-2.5 w-2.5 rounded-full bg-[#EF4444]" /> High
                </span>
              </div>
            </div>
          </div>

          <aside>
            <h3 className="mb-3 text-[16px] font-semibold text-[#101936]">Latest Alerts</h3>
            <div className="space-y-3">
              {latestAlerts.map((alert) => (
                <AlertCard key={alert.id} alert={alert} />
              ))}
            </div>
            <Link to="/notifications" className="mt-3 inline-block text-[12px] font-medium text-[#1769E8]">
              View All Alerts
            </Link>
          </aside>
        </div>
      </section>

      <section className="mt-6 grid gap-4 sm:grid-cols-2 xl:grid-cols-4">
        <StatCard
          icon={<Droplets className="h-5 w-5" />}
          value={12}
          label="Active Floods"
          hint="High risk areas"
          iconClassName="bg-[#FEE2E2] text-[#EF4444]"
        />
        <StatCard
          icon={<HeartHandshake className="h-5 w-5" />}
          value={45}
          label="NGOs Available"
          hint="Across Malaysia"
          iconClassName="bg-[#DBEAFE] text-[#1769E8]"
        />
        <StatCard
          icon={<Users className="h-5 w-5" />}
          value={320}
          label="Active Volunteers"
          hint="Ready to help"
          iconClassName="bg-[#DCFCE7] text-[#16A34A]"
        />
        <StatCard
          icon={<ShieldAlert className="h-5 w-5" />}
          value={85}
          label="Emergency Reports"
          hint="Today"
          iconClassName="bg-[#FEF3C7] text-[#D97706]"
        />
      </section>
    </div>
  )
}
