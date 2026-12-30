import type { Metadata, Viewport } from "next";
import { Host_Grotesk } from "next/font/google";
import { shastra, site } from "@/lib/site";
import "./globals.css";

const hostGrotesk = Host_Grotesk({
  variable: "--font-host",
  subsets: ["latin"],
  display: "swap",
});

const title = "DYNVAULT | Hardware, IoT and software, built as one";

export const metadata: Metadata = {
  metadataBase: new URL(site.url),
  title,
  description: site.description,
  alternates: { canonical: "/" },
  openGraph: { title, description: site.description, siteName: site.name, type: "website", url: "/" },
  twitter: { card: "summary_large_image", title, description: site.description },
};

export const viewport: Viewport = { themeColor: "#02050a" };

/**
 * Chromium fetches the SHASTRA document once a visitor shows intent (hover,
 * pointer down) and ignores this otherwise. Nothing is fetched on page load.
 */
const speculationRules = JSON.stringify({
  prefetch: [{ urls: [shastra.url], eagerness: "moderate", referrer_policy: "strict-origin" }],
});

export default function RootLayout({ children }: LayoutProps<"/">) {
  return (
    <html lang="en" data-scroll-behavior="smooth" className={hostGrotesk.variable}>
      <head>
        <link rel="dns-prefetch" href={shastra.origin} />
      </head>
      <body>
        {children}
        <script type="speculationrules" dangerouslySetInnerHTML={{ __html: speculationRules }} />
      </body>
    </html>
  );
}
