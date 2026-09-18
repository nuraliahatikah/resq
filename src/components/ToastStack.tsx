import { X } from 'lucide-react'
import { useApp } from '../context/AppContext'

export function ToastStack() {
  const { toasts, dismissToast } = useApp()

  return (
    <div className="pointer-events-none fixed right-4 bottom-4 z-50 flex w-[min(92vw,320px)] flex-col gap-2">
      {toasts.map((toast) => (
        <div
          key={toast.id}
          className={`pointer-events-auto flex items-start justify-between gap-3 rounded-xl border px-3 py-2.5 text-[13px] shadow-sm ${
            toast.tone === 'error'
              ? 'border-red-100 bg-[#FEE2E2] text-[#991B1B]'
              : toast.tone === 'info'
                ? 'border-blue-100 bg-blue-50 text-[#1E3A8A]'
                : 'border-green-100 bg-[#DCFCE7] text-[#166534]'
          }`}
        >
          <p>{toast.message}</p>
          <button type="button" onClick={() => dismissToast(toast.id)} aria-label="Dismiss notification">
            <X className="h-3.5 w-3.5" />
          </button>
        </div>
      ))}
    </div>
  )
}
