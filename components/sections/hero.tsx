import { ArrowDown } from "lucide-react";
import { getImageProps } from "next/image";
import { Button } from "@/components/ui/button";

const alt =
  "The Dynvault mark built as a machined object: a white shell with a glowing seam, a blue glass key piece and a live circuit board inside.";

/** One scene, composed separately for wide and tall screens. */
function scene(state: "off" | "on") {
  const common = { alt: state === "on" ? alt : "", sizes: "100vw", quality: 85 };
  const wide = getImageProps({ ...common, src: `/images/hero/wide-${state}.webp`, width: 2432, height: 1368 }).props;
  const tall = getImageProps({ ...common, src: `/images/hero/tall-${state}.webp`, width: 1020, height: 1530 }).props;
  return { wide, tall };
}

export function Hero() {
  return (
    <div id="top" className="hero-track">
      <section className="hero" aria-labelledby="hero-title">
        <div className="hero-scene">
          {(["off", "on"] as const).map((state) => {
            const { wide, tall } = scene(state);
            return (
              <picture key={state}>
                <source media="(min-width: 64rem)" srcSet={wide.srcSet} sizes="100vw" />
                {/* eslint-disable-next-line jsx-a11y/alt-text -- alt comes from getImageProps */}
                <img
                  {...tall}
                  loading="eager"
                  fetchPriority={state === "off" ? "high" : "low"}
                  className={state === "on" ? "hero-power" : undefined}
                />
              </picture>
            );
          })}
        </div>
        <div className="hero-content shell">
          <h1 id="hero-title" className="hero-title">
            <span className="hero-line">
              <span>Where </span>
            </span>
            <span className="hero-line">
              <span>hardware meets </span>
            </span>
            <span className="hero-line">
              <span>intelligence.</span>
            </span>
          </h1>
          <div className="hero-copy">
            <p>
              Dynvault brings hardware, IoT and software together to transform real-world challenges into meaningful
              technology solutions.
            </p>
            <div className="mt-7 flex flex-wrap gap-3 lg:mt-8">
              <Button asChild variant="white">
                <a href="#products">
                  See our latest product
                  <ArrowDown
                    aria-hidden
                    className="transition-transform duration-500 ease-out-soft group-hover/button:translate-y-0.5"
                  />
                </a>
              </Button>
              <Button asChild variant="ghost">
                <a href="#about">About Dynvault</a>
              </Button>
            </div>
          </div>
        </div>
      </section>
    </div>
  );
}
