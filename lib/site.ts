/** Company facts and links used across the site. Edit them here. */
export const site = {
  name: "DYNVAULT",
  legalName: "Dynvault Private Limited",
  description:
    "We bring hardware, IoT and software together to transform real-world challenges into meaningful technology solutions.",
  /** Published on the SHASTRA website. */
  email: "connect.dynvault@gmail.com",
  linkedin: "https://www.linkedin.com/company/dynvault/",
  /** Set NEXT_PUBLIC_SITE_URL once the production domain is known. */
  url:
    process.env.NEXT_PUBLIC_SITE_URL ??
    // Set by Cloudflare Pages during the build.
    process.env.CF_PAGES_URL ??
    "http://localhost:3000",
} as const;

/** Set NEXT_PUBLIC_SHASTRA_URL when SHASTRA moves, e.g. to https://shastra.example.com/. See README.md. */
const shastraUrl = new URL(process.env.NEXT_PUBLIC_SHASTRA_URL || "https://shastra-website-nine.vercel.app/");

export const shastra = {
  origin: shastraUrl.origin,
  url: shastraUrl.href,
} as const;

export const navLinks = [
  { label: "Home", href: "#top" },
  { label: "About", href: "#about" },
  { label: "Products", href: "#products" },
  { label: "Technology", href: "#technology" },
  { label: "Contact", href: "#contact" },
] as const;
