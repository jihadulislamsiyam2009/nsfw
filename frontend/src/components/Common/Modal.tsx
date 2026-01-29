import type { PropsWithChildren } from 'react'

import { classNames } from '@/utils/helpers'

type Props = PropsWithChildren<{
  title: string
  isOpen: boolean
  onClose: () => void
  className?: string
}>

export function Modal({ title, isOpen, onClose, children, className }: Props) {
  if (!isOpen) return null

  return (
    <div className="fixed inset-0 z-50 flex items-center justify-center bg-black/60 p-4">
      <div className={classNames('w-full max-w-lg rounded bg-slate-900 shadow', className)}>
        <div className="flex items-center justify-between border-b border-slate-800 p-4">
          <h2 className="text-sm font-semibold">{title}</h2>
          <button className="text-slate-400 hover:text-slate-200" onClick={onClose}>
            ✕
          </button>
        </div>
        <div className="p-4">{children}</div>
      </div>
    </div>
  )
}
