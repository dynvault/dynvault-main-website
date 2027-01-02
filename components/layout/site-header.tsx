import Image from "next/image";
import { ProductLink } from "@/components/product-link";
import { ShastraMark } from "@/components/shastra-mark";
import { Button, ButtonParts } from "@/components/ui/button";
import { site } from "@/lib/site";
import { MobileMenu } from "./mobile-menu";
import { NavLinks } from "./nav-links";

export function SiteHeader() {
  return (
    <header className="site-header">
      <div className="nav-island">
        <a href="#top" className="flex h-12 items-center pr-3 pl-3 lg:pl-4">
          <Image
            src="/brand/wordmark-white"
            alt={`${site.name}, home`}
            width={800}
            height={209}
            sizes="128px"
            loading="eager"
            className="h-auto w-[7.25rem] lg:w-[7.5rem]"
          />
        </a>
        <NavLinks />
        <Button asChild size="sm" className="max-lg:hidden">
          <ProductLink>
            <ButtonParts icon={<ShastraMark />}>Explore SHASTRA</ButtonParts>
          </ProductLink>
        </Button>
        <MobileMenu />
      </div>
    </header>
  );
}
