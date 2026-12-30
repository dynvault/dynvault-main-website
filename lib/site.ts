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
    (process.env.VERCEL_PROJECT_PRODUCTION_URL
      ? `https://${process.env.VERCEL_PROJECT_PRODUCTION_URL}`
      : "http://localhost:3000"),
} as const;

export const shastra = {
  origin: "https://shastra-website-nine.vercel.app",
  url: "https://shastra-website-nine.vercel.app/",
} as const;

export const navLinks = [
  { label: "Home", href: "#top" },
  { label: "About", href: "#about" },
  { label: "Products", href: "#products" },
  { label: "Technology", href: "#technology" },
  { label: "Contact", href: "#contact" },
] as const;
