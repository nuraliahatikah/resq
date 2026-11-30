import {
  createContext,
  useCallback,
  useContext,
  useMemo,
  useState,
  type ReactNode,
} from 'react'
import {
  defaultProfile,
  inventory as seedInventory,
  missions as seedMissions,
  seedNotifications,
  seedReports,
} from '../data/mockData'
import type {
  AppNotification,
  EmergencyReport,
  InventoryItem,
  ResourceRequest,
  UserProfile,
  VolunteerMission,
} from '../types'

interface Toast {
  id: string
  message: string
  tone: 'success' | 'error' | 'info'
}

interface AppContextValue {
  user: UserProfile | null
  profile: UserProfile
  reports: EmergencyReport[]
  missions: VolunteerMission[]
  appliedMissionIds: string[]
  notifications: AppNotification[]
  inventory: InventoryItem[]
  resourceRequests: ResourceRequest[]
  toasts: Toast[]
  login: (email: string, role: UserProfile['role']) => void
  logout: () => void
  addReport: (report: Omit<EmergencyReport, 'id' | 'createdAt' | 'status'>) => void
  applyMission: (id: string) => boolean
  selectNotification: (id: string) => void
  selectedNotificationId: string
  markNotificationRead: (id: string) => void
  requestResources: (item: string, quantity: number, notes: string) => void
  updateProfile: (next: Partial<UserProfile>) => void
  changePassword: (current: string, next: string) => { ok: boolean; message: string }
  showToast: (message: string, tone?: Toast['tone']) => void
  dismissToast: (id: string) => void
}

const AppContext = createContext<AppContextValue | null>(null)

function nowLabel() {
  const now = new Date()
  const date = now.toLocaleDateString('en-MY', {
    day: '2-digit',
    month: 'long',
    year: 'numeric',
    timeZone: 'Asia/Kuala_Lumpur',
  })
  const time = now.toLocaleTimeString('en-MY', {
    hour: '2-digit',
    minute: '2-digit',
    timeZone: 'Asia/Kuala_Lumpur',
  })
  return `${date}, ${time}`
}

export function AppProvider({ children }: { children: ReactNode }) {
  const [user, setUser] = useState<UserProfile | null>(null)
  const [profile, setProfile] = useState<UserProfile>(defaultProfile)
  const [reports, setReports] = useState<EmergencyReport[]>(seedReports)
  const [missions] = useState<VolunteerMission[]>(seedMissions)
  const [appliedMissionIds, setAppliedMissionIds] = useState<string[]>([])
  const [notifications, setNotifications] = useState<AppNotification[]>(seedNotifications)
  const [selectedNotificationId, setSelectedNotificationId] = useState('n1')
  const [inventory, setInventory] = useState<InventoryItem[]>(seedInventory)
  const [resourceRequests, setResourceRequests] = useState<ResourceRequest[]>([])
  const [toasts, setToasts] = useState<Toast[]>([])

  const dismissToast = useCallback((id: string) => {
    setToasts((current) => current.filter((toast) => toast.id !== id))
  }, [])

  const showToast = useCallback(
    (message: string, tone: Toast['tone'] = 'success') => {
      const id = crypto.randomUUID()
      setToasts((current) => [...current, { id, message, tone }])
      window.setTimeout(() => dismissToast(id), 3200)
    },
    [dismissToast],
  )

  const login = useCallback(
    (email: string, role: UserProfile['role']) => {
      const next: UserProfile = {
        ...profile,
        email,
        role,
        roleLabel: role === 'ngo' ? 'NGO Coordinator' : 'Public Volunteer',
        organization: role === 'ngo' ? 'NGO Malaysia' : 'RESQ Volunteer Network',
      }
      setProfile(next)
      setUser(next)
      showToast('Welcome back to RESQ')
    },
    [profile, showToast],
  )

  const logout = useCallback(() => {
    setUser(null)
    showToast('You have been signed out', 'info')
  }, [showToast])

  const addReport = useCallback(
    (report: Omit<EmergencyReport, 'id' | 'createdAt' | 'status'>) => {
      const createdAt = nowLabel()
      const id = crypto.randomUUID()
      setReports((current) => [
        {
          ...report,
          id,
          createdAt,
          status: 'New',
        },
        ...current,
      ])
      setNotifications((current) => [
        {
          id: crypto.randomUUID(),
          kind: 'report',
          title: 'New Emergency Report',
          location: report.location,
          date: '22 July 2026',
          time: createdAt.split(', ')[1] ?? 'Now',
          datetimeLabel: createdAt,
          description: report.description,
          unread: true,
          meta: `From: ${report.location}`,
        },
        ...current,
      ])
      showToast('Emergency report submitted')
    },
    [showToast],
  )

  const applyMission = useCallback(
    (id: string) => {
      if (appliedMissionIds.includes(id)) return false
      setAppliedMissionIds((current) => [...current, id])
      showToast('You have applied for this mission')
      return true
    },
    [appliedMissionIds, showToast],
  )

  const selectNotification = useCallback((id: string) => {
    setSelectedNotificationId(id)
    setNotifications((current) =>
      current.map((item) => (item.id === id ? { ...item, unread: false } : item)),
    )
  }, [])

  const markNotificationRead = useCallback((id: string) => {
    setNotifications((current) =>
      current.map((item) => (item.id === id ? { ...item, unread: false } : item)),
    )
  }, [])

  const requestResources = useCallback(
    (item: string, quantity: number, notes: string) => {
      setResourceRequests((current) => [
        {
          id: crypto.randomUUID(),
          item,
          quantity,
          notes,
          createdAt: nowLabel(),
        },
        ...current,
      ])
      setInventory((current) =>
        current.map((row) =>
          row.item === item
            ? {
                ...row,
                reserved: row.reserved + quantity,
                available: Math.max(0, row.available - quantity),
              }
            : row,
        ),
      )
      showToast('Stock request submitted')
    },
    [showToast],
  )

  const updateProfile = useCallback(
    (next: Partial<UserProfile>) => {
      setProfile((current) => {
        const merged = { ...current, ...next }
        setUser((userState) => (userState ? merged : userState))
        return merged
      })
      showToast('Profile updated')
    },
    [showToast],
  )

  const changePassword = useCallback(
    (current: string, next: string) => {
      if (!current || !next) {
        return { ok: false, message: 'Please fill in all password fields.' }
      }
      if (next.length < 8) {
        return { ok: false, message: 'New password must be at least 8 characters.' }
      }
      showToast('Password updated')
      return { ok: true, message: 'Password updated' }
    },
    [showToast],
  )

  const value = useMemo<AppContextValue>(
    () => ({
      user,
      profile,
      reports,
      missions,
      appliedMissionIds,
      notifications,
      inventory,
      resourceRequests,
      toasts,
      login,
      logout,
      addReport,
      applyMission,
      selectNotification,
      selectedNotificationId,
      markNotificationRead,
      requestResources,
      updateProfile,
      changePassword,
      showToast,
      dismissToast,
    }),
    [
      user,
      profile,
      reports,
      missions,
      appliedMissionIds,
      notifications,
      inventory,
      resourceRequests,
      toasts,
      login,
      logout,
      addReport,
      applyMission,
      selectNotification,
      selectedNotificationId,
      markNotificationRead,
      requestResources,
      updateProfile,
      changePassword,
      showToast,
      dismissToast,
    ],
  )

  return <AppContext.Provider value={value}>{children}</AppContext.Provider>
}

export function useApp() {
  const ctx = useContext(AppContext)
  if (!ctx) throw new Error('useApp must be used within AppProvider')
  return ctx
}
