import type { PropsWithChildren } from 'react'

import { Header } from './Header'

export function MainLayout({ children }: PropsWithChildren) {
  return (
    <div className="flex h-full flex-col">
      <Header />
      <main className="flex-1 overflow-hidden">{children}</main>
    </div>
  )
}
