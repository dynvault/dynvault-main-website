import { ArrowUpRight } from "lucide-react";
import { cacheLife } from "next/cache";
import Image from "next/image";
import { ProductLink } from "@/components/product-link";
import { navLinks, site } from "@/lib/site";

/** Cached and refreshed daily, so the year rolls over without a redeploy. */
async function CopyrightYear() {
  "use cache";
  cacheLife("days");
  return <>{new Date().getFullYear()}</>;
}

export function SiteFooter() {
  return (
    <footer id="contact" className="footer">
      <div className="shell">
        <div className="footer-top">
          <h2 className="display footer-statement">Bring us a problem worth solving.</h2>
          <a href={`mailto:${site.email}`} className="footer-leaf group">
            <span className="flex items-start justify-between gap-6">
              <span className="text-[1.375rem] leading-snug font-medium tracking-[-0.02em] lg:text-[1.75rem]">
                Tell us what you want to build, protect or improve.
              </span>
              <ArrowUpRight
                aria-hidden
                className="size-9 shrink-0 stroke-[1.5] transition-transform duration-500 ease-out-soft group-hover:translate-x-1 group-hover:-translate-y-1 lg:size-12"
              />
            </span>
            <span className="text-[1.0625rem] font-medium break-all underline decoration-1 underline-offset-[6px] lg:text-xl">
              {site.email}
            </span>
          </a>
        </div>

        <div className="footer-base">
          <div>
            <Image
              src="/brand/wordmark-white.webp"
              alt={site.name}
              width={800}
              height={209}
              sizes="(min-width: 1024px) 260px, 200px"
              className="h-auto w-[12.5rem] lg:w-[16.25rem]"
            />
            <p className="mt-5 text-white/70">Hardware, IoT and software, built as one.</p>
          </div>
          <nav aria-label="Footer" className="grid grid-cols-2 gap-10 sm:gap-20">
            <ul className="space-y-1">
              {navLinks.slice(0, 4).map((link) => (
                <li key={link.href}>
                  <a href={link.href} className="footer-link">
                    {link.label}
                  </a>
                </li>
              ))}
            </ul>
            <ul className="space-y-1">
              <li>
                <ProductLink className="footer-link">
                  SHASTRA <ArrowUpRight aria-hidden className="size-4" />
                </ProductLink>
              </li>
              <li>
                <a href={site.linkedin} className="footer-link">
                  LinkedIn <ArrowUpRight aria-hidden className="size-4" />
                </a>
              </li>
              <li>
                <a href={`mailto:${site.email}`} className="footer-link">
                  Email
                </a>
              </li>
            </ul>
          </nav>
        </div>
        <p className="mt-14 pb-10 text-[0.9375rem] text-white/60 lg:mt-20">
          &copy; <CopyrightYear /> {site.legalName}. All rights reserved.
        </p>
      </div>
    </footer>
  );
}
