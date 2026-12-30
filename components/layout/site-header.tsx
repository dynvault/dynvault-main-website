import { ArrowUpRight } from "lucide-react";
import Image from "next/image";
import { ProductLink } from "@/components/product-link";
import { Button } from "@/components/ui/button";
import { site } from "@/lib/site";
import { MobileMenu } from "./mobile-menu";
import { NavLinks } from "./nav-links";

export function SiteHeader() {
  return (
    <header className="site-header">
      <div className="nav-island">
        <a href="#top" className="flex h-12 items-center pr-3 pl-3 lg:pl-4">
          <Image
            src="/brand/wordmark-white.webp"
            alt={`${site.name}, home`}
            width={800}
            height={209}
            sizes="128px"
            loading="eager"
            className="h-auto w-[7.25rem] lg:w-[7.5rem]"
          />
        </a>
        <NavLinks />
        <Button asChild size="sm" variant="white" className="hidden lg:inline-flex">
          <ProductLink>
            Explore SHASTRA
            <ArrowUpRight aria-hidden />
          </ProductLink>
        </Button>
        <MobileMenu />
      </div>
    </header>
  );
}
