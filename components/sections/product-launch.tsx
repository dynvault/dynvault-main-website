import { ArrowUpRight } from "lucide-react";
import Image from "next/image";
import { ProductLink } from "@/components/product-link";
import { Button } from "@/components/ui/button";

export function ProductLaunch() {
  return (
    <section id="products" className="launch" aria-labelledby="shastra-title">
      <div className="shell relative">
        <p className="text-center text-[0.9375rem] font-medium tracking-[0.08em] text-sky">OUR LATEST INNOVATION</p>
        <h2 id="shastra-title" className="mt-5 text-center lg:mt-7">
          <span className="block text-[1.75rem] font-medium tracking-[-0.03em] lg:text-[2.75rem]">Introducing </span>
          <span className="launch-name">SHASTRA.</span>
        </h2>
        <div className="launch-body">
          <p className="launch-lede reveal">
            Bringing intelligent monitoring and connected technology into the real world.
          </p>
          <Image
            src="/images/shastra/tracker-cutaway.webp"
            alt="SHASTRA tracker cut open to show the antenna, circuit board and battery inside its threaded body"
            width={944}
            height={1600}
            sizes="(min-width: 1024px) 34vw, 72vw"
            className="launch-device"
          />
          <div className="launch-action reveal">
            <p>
              A tracker in the trunk, a gateway above the farm and an app in your hand, made to protect high-value
              trees.
            </p>
            <Button asChild variant="white" className="mt-7">
              <ProductLink>
                Explore SHASTRA
                <ArrowUpRight aria-hidden className="transition-transform duration-500 ease-out-soft group-hover/button:translate-x-0.5 group-hover/button:-translate-y-0.5" />
              </ProductLink>
            </Button>
          </div>
        </div>
      </div>
    </section>
  );
}
