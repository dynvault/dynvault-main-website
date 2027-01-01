import type { Metadata, Viewport } from "next";
import { Host_Grotesk } from "next/font/google";
import { ProductPrefetch } from "@/components/product-link";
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

export const viewport: Viewport = { themeColor: "#b9ceff" };

export default function RootLayout({ children }: LayoutProps<"/">) {
  return (
    <html lang="en" data-scroll-behavior="smooth" className={hostGrotesk.variable}>
      <head>
        <link rel="dns-prefetch" href={shastra.origin} />
      </head>
      <body>
        {children}
        <ProductPrefetch />
      </body>
    </html>
  );
}
