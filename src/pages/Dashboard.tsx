import { Activity, AlertTriangle, Package, Users } from 'lucide-react'
import type { ReactNode } from 'react'
import {
  Bar,
  BarChart,
  CartesianGrid,
  Cell,
  Legend,
  Line,
  LineChart,
  Pie,
  PieChart,
  ResponsiveContainer,
  Tooltip,
  XAxis,
  YAxis,
} from 'recharts'
import { ChartCard } from '../components/ChartCard'
import { OrgBadge } from '../components/OrgBadge'
import { floodTrend, reportsByState, resourceDistribution } from '../data/mockData'
import { useApp } from '../context/AppContext'

const barColors = ['#14B8A6', '#F59E0B', '#3B82F6', '#EF4444']

export default function Dashboard() {
  const { reports, resourceRequests } = useApp()
  const totalReports = 85 + Math.max(0, reports.length - 1)

  return (
    <div className="flex-1 px-5 py-6 lg:px-8">
      <OrgBadge />
      <h1 className="mb-5 text-[22px] font-semibold text-[#101936]">Dashboard Overview</h1>

      <div className="grid gap-4 sm:grid-cols-2 xl:grid-cols-4">
        <Metric
          label="Total Reports"
          value={totalReports}
          hint="+12 today"
          icon={<Activity className="h-4 w-4" />}
          tone="bg-[#DBEAFE] text-[#1769E8]"
        />
        <Metric
          label="Active Volunteers"
          value={320}
          hint="+30 today"
          icon={<Users className="h-4 w-4" />}
          tone="bg-[#DCFCE7] text-[#16A34A]"
        />
        <Metric
          label="High Risk Areas"
          value={12}
          hint="+3 new"
          icon={<AlertTriangle className="h-4 w-4" />}
          tone="bg-[#FEE2E2] text-[#DC2626]"
        />
        <Metric
          label="Resource Requests"
          value={23 + resourceRequests.length}
          hint="+5 today"
          icon={<Package className="h-4 w-4" />}
          tone="bg-[#FEF3C7] text-[#D97706]"
        />
      </div>

      <div className="mt-5 grid gap-4 xl:grid-cols-3">
        <ChartCard title="Flood Prediction Trend" subtitle="Next 7 Days">
          <ResponsiveContainer width="100%" height="100%">
            <LineChart data={floodTrend}>
              <CartesianGrid strokeDasharray="3 3" stroke="#EEF2F7" />
              <XAxis dataKey="date" tick={{ fontSize: 11 }} />
              <YAxis tick={{ fontSize: 11 }} />
              <Tooltip />
              <Line type="monotone" dataKey="riskIndex" stroke="#1769E8" strokeWidth={2.5} dot={{ r: 3 }} />
            </LineChart>
          </ResponsiveContainer>
        </ChartCard>

        <ChartCard title="Reports by State">
          <ResponsiveContainer width="100%" height="100%">
            <PieChart>
              <Pie data={reportsByState} dataKey="value" nameKey="name" innerRadius={48} outerRadius={72} paddingAngle={2}>
                {reportsByState.map((entry) => (
                  <Cell key={entry.name} fill={entry.color} />
                ))}
              </Pie>
              <Legend wrapperStyle={{ fontSize: 11 }} />
              <Tooltip />
            </PieChart>
          </ResponsiveContainer>
        </ChartCard>

        <ChartCard title="Resource Distribution">
          <ResponsiveContainer width="100%" height="100%">
            <BarChart data={resourceDistribution}>
              <CartesianGrid strokeDasharray="3 3" stroke="#EEF2F7" />
              <XAxis dataKey="name" tick={{ fontSize: 11 }} />
              <YAxis tick={{ fontSize: 11 }} />
              <Tooltip />
              <Bar dataKey="value" radius={[4, 4, 0, 0]}>
                {resourceDistribution.map((entry, index) => (
                  <Cell key={entry.name} fill={barColors[index % barColors.length]} />
                ))}
              </Bar>
            </BarChart>
          </ResponsiveContainer>
        </ChartCard>
      </div>
    </div>
  )
}

function Metric({
  label,
  value,
  hint,
  icon,
  tone,
}: {
  label: string
  value: number
  hint: string
  icon: ReactNode
  tone: string
}) {
  return (
    <article className="rounded-xl border border-gray-100 bg-white p-4 shadow-sm">
      <div className="flex items-start justify-between">
        <div>
          <p className="text-[12px] text-[#64748B]">{label}</p>
          <p className="mt-1 text-[26px] font-bold text-[#101936]">{value}</p>
          <p className="mt-1 text-[11px] text-[#16A34A]">{hint}</p>
        </div>
        <span className={`grid h-8 w-8 place-items-center rounded-lg ${tone}`}>{icon}</span>
      </div>
    </article>
  )
}
