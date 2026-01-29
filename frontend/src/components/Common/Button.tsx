import type { ButtonHTMLAttributes } from 'react'

import { classNames } from '@/utils/helpers'

type Props = ButtonHTMLAttributes<HTMLButtonElement> & {
  variant?: 'primary' | 'secondary' | 'danger'
}

export function Button({ className, variant = 'primary', ...props }: Props) {
  const base =
    'inline-flex items-center justify-center gap-2 rounded px-3 py-2 text-sm font-medium transition focus:outline-none focus:ring-2 focus:ring-slate-400 disabled:opacity-50'

  const styles =
    variant === 'primary'
      ? 'bg-indigo-600 hover:bg-indigo-500'
      : variant === 'danger'
        ? 'bg-red-600 hover:bg-red-500'
        : 'bg-slate-800 hover:bg-slate-700'

  return <button className={classNames(base, styles, className)} {...props} />
}
