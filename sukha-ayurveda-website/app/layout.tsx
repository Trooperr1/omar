import type { Metadata } from 'next'
import './globals.css'

export const metadata: Metadata = {
  title: 'Sukha Ayurveda - Ayurvedic & Energetic Body Treatments',
  description: 'In the heart of the Illiez valley, discover Ayurvedic and energetic body treatments specifically adapted to your needs. ASCA Accredited Therapist.',
  keywords: 'ayurveda, massage, sonosensory, wellness, pregnancy, sports therapy, stress relief',
}

export default function RootLayout({
  children,
}: {
  children: React.ReactNode
}) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  )
}
