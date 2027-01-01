/** Company facts and links used across the site. Edit them here. */
export const site = {
  name: "DYNVAULT",
  legalName: "Dynvault Private Limited",
  description:
    "We bring hardware, IoT and software together to transform real-world challenges into meaningful technology solutions.",
  /** Published on the SHASTRA website. */
  email: "connect.dynvault@gmail.com",
  phone: { display: "+91 78990 33043", href: "tel:+917899033043" },
  linkedin: "https://www.linkedin.com/company/dynvault/",
  /** The production address: canonical URL and social previews. NEXT_PUBLIC_SITE_URL replaces it at build time. */
  url: process.env.NEXT_PUBLIC_SITE_URL || "https://dynvault.in",
} as const;

/** SHASTRA shares this site's parent domain, so browsers may load it in advance. See README.md. */
const shastraUrl = new URL(process.env.NEXT_PUBLIC_SHASTRA_URL || "https://shastra.dynvault.in/");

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
