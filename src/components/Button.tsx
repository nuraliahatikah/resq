import type { ButtonHTMLAttributes, ReactNode } from 'react'

type Variant = 'primary' | 'secondary' | 'danger' | 'success' | 'ghost'

interface ButtonProps extends ButtonHTMLAttributes<HTMLButtonElement> {
  variant?: Variant
  children: ReactNode
}

const styles: Record<Variant, string> = {
  primary: 'bg-[#1769E8] text-white hover:bg-[#0D6EFD]',
  secondary: 'bg-white text-[#1769E8] border border-[#1769E8] hover:bg-blue-50',
  danger: 'bg-[#DC2626] text-white hover:bg-[#b91c1c]',
  success: 'bg-[#16A34A] text-white hover:bg-[#15803d]',
  ghost: 'bg-transparent text-[#1769E8] hover:bg-blue-50',
}

export function Button({
  variant = 'primary',
  className = '',
  children,
  type = 'button',
  ...props
}: ButtonProps) {
  return (
    <button
      type={type}
      className={`inline-flex items-center justify-center rounded-md px-4 py-2 text-[13px] font-medium transition-all duration-200 disabled:cursor-not-allowed disabled:opacity-60 ${styles[variant]} ${className}`}
      {...props}
    >
      {children}
    </button>
  )
}
