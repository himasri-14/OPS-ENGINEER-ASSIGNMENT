import type { Metadata } from "next"; import "./globals.css";
export const metadata: Metadata = { title: "QuickMove RFQ Autopilot", description: "Exception-first moving vendor RFQ automation.", openGraph: { title: "QuickMove RFQ Autopilot", description: "One brief in. Exceptions out.", images: [{ url: "/og.png", width: 1536, height: 1024, alt: "QuickMove RFQ Autopilot" }] }, twitter: { card: "summary_large_image", images: ["/og.png"] } };
export default function RootLayout({ children }: Readonly<{ children: React.ReactNode }>) { return <html lang="en"><body>{children}</body></html>; }
