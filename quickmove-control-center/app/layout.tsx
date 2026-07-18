import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "QuickMove Operations Map",
  description: "An interactive systems map of QuickMove's end-to-end relocation operation.",
  openGraph: {
    title: "QuickMove Operations Map",
    description: "One customer journey. Five interlocking operations.",
    images: [{ url: "/og.png", width: 1200, height: 630, alt: "QuickMove Operations Map" }],
  },
  twitter: { card: "summary_large_image", title: "QuickMove Operations Map", images: ["/og.png"] },
  icons: { icon: "/favicon.svg", shortcut: "/favicon.svg" },
};

export default function RootLayout({ children }: Readonly<{ children: React.ReactNode }>) {
  return <html lang="en"><body>{children}</body></html>;
}
