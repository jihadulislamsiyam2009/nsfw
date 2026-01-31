import type { Metadata } from 'next'
import { Inter } from 'next/font/google'
import './globals.css'

const inter = Inter({ subsets: ['latin'] })

export const metadata: Metadata = {
  title: 'Tomato AI - AI-Powered Photo & Video Enhancement',
  description: 'More powerful than Remini and Topaz AI - Enhance your photos and videos with cutting-edge AI technology',
  keywords: ['AI', 'photo enhancement', 'video enhancement', 'upscale', 'super-resolution', 'Tomato AI'],
}

export default function RootLayout({
  children,
}: {
  children: React.ReactNode
}) {
  return (
    <html lang="en" suppressHydrationWarning>
      <body className={inter.className}>{children}</body>
    </html>
  )
}
