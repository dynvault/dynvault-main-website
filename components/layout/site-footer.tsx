import { ArrowUpRight, Mail, Phone } from "lucide-react";
import { BigWordmark, KeyPiece } from "@/components/layout/big-wordmark";
import { CurrentYear } from "@/components/layout/current-year";
import { ProductLink } from "@/components/product-link";
import { Button, ButtonParts } from "@/components/ui/button";
import { navLinks, site } from "@/lib/site";

const contacts = [
  { label: "Email", value: site.email, href: `mailto:${site.email}`, Icon: Mail },
  { label: "Call", value: site.phone.display, href: site.phone.href, Icon: Phone },
];

export function SiteFooter() {
  return (
    <footer id="contact" className="footer">
      <div className="shell footer-main">
        <div className="footer-top">
          <h2 className="display footer-statement">
            Bring us a problem worth{" "}
            <span className="whitespace-nowrap">
              solving<span className="sr-only">.</span>
              <KeyPiece className="footer-stop" />
            </span>
          </h2>
          <div>
            <p className="footer-invite">Tell us what you want to build, protect or improve.</p>
            <div className="footer-contact">
              {contacts.map(({ label, value, href, Icon }) => (
                <Button key={label} asChild>
                  <a href={href} aria-label={`${label}: ${value}`}>
                    <ButtonParts icon={<Icon />}>
                      <span className="footer-way">{label}</span>
                      <span className="footer-value">{value}</span>
                    </ButtonParts>
                  </a>
                </Button>
              ))}
            </div>
          </div>
        </div>

        <div className="footer-base">
          <div>
            <p className="footer-line">Hardware, IoT and software, built as one.</p>
            <p className="footer-legal">
              &copy; <CurrentYear /> {site.legalName}. All rights reserved.
            </p>
          </div>
          <nav aria-label="Footer" className="footer-nav">
            <ul>
              {navLinks.slice(0, 4).map((link) => (
                <li key={link.href}>
                  <a href={link.href} className="footer-link">
                    {link.label}
                  </a>
                </li>
              ))}
            </ul>
            <ul>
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
            </ul>
          </nav>
        </div>

      </div>

      <div className="footer-panel">
        <div className="shell">
          <BigWordmark />
        </div>
      </div>
    </footer>
  );
}
