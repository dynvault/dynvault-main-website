import { SiteFooter } from "@/components/layout/site-footer";
import { SiteHeader } from "@/components/layout/site-header";
import { About } from "@/components/sections/about";
import { Crafts } from "@/components/sections/crafts";
import { Hero } from "@/components/sections/hero";
import { ProductLaunch } from "@/components/sections/product-launch";
import { Technology } from "@/components/sections/technology";

export default function HomePage() {
  return (
    <>
      <a href="#main" className="skip-link">
        Skip to content
      </a>
      <SiteHeader />
      <main id="main">
        <Hero />
        <About />
        <ProductLaunch />
        <Technology />
        <Crafts />
      </main>
      <SiteFooter />
    </>
  );
}
