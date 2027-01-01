import { ArrowDown } from "lucide-react";
import { getImageProps } from "next/image";
import { Button, ButtonParts } from "@/components/ui/button";

export function Hero() {
  const wide = getImageProps({ src: "/hero/wide", alt: "", width: 3840, height: 2160, sizes: "100vw" });
  const tall = getImageProps({ src: "/hero/tall", alt: "", width: 1600, height: 2600, sizes: "100vw" });

  return (
    <>
      {/* Target for "Home". The hero itself is pinned, so a link to it would not scroll. */}
      <div id="top" className="pointer-events-none absolute inset-x-0 top-0 h-svh" />
      <div className="hero-track">
        <section className="hero" aria-labelledby="hero-title">
          <picture className="hero-scene">
            <source media="(min-aspect-ratio: 1/1)" srcSet={wide.props.srcSet} sizes="100vw" />
            <img
              {...tall.props}
              alt="The Dynvault mark as a large metal object lying on a soft blue surface, with a blue glass key piece and a live circuit board inside"
              loading="eager"
              fetchPriority="high"
            />
          </picture>
          <div className="hero-content">
            <h1 id="hero-title" className="hero-title">
              <span className="block">Where hardware </span>
              <span className="block">meets intelligence.</span>
            </h1>
            <p className="hero-lead">
              Dynvault brings hardware, IoT and software together to transform real-world challenges into meaningful
              technology solutions.
            </p>
            <div className="hero-actions">
              <Button asChild variant="ink">
                <a href="#products">
                  <ButtonParts icon={<ArrowDown />}>See our latest product</ButtonParts>
                </a>
              </Button>
              <a href="#about" className="line-link">
                About Dynvault
              </a>
            </div>
          </div>
        </section>
      </div>
    </>
  );
}
