import { ArrowDown } from "lucide-react";
import { getImageProps } from "next/image";
import { Button, ButtonParts } from "@/components/ui/button";

const alt =
  "The Dynvault mark as a machined metal object: polished edges, a blue glass key piece and a live circuit board inside. Lines of light run from it across a dark floor.";

/** The same scene, lights off and lights on, framed separately for wide and tall windows. */
const scenes = [
  { state: "off", alt: "", priority: "low" },
  { state: "on", alt, priority: "high" },
] as const;

export function Hero() {
  return (
    <>
      {/* Target for "Home". The hero itself is pinned, so a link to it would not scroll. */}
      <div id="top" className="pointer-events-none absolute inset-x-0 top-0 h-svh" />
      <div className="hero-track">
        <section className="hero" aria-labelledby="hero-title">
          <div className="hero-scene">
            {scenes.map((scene) => {
              const wide = getImageProps({ src: `/hero/wide-${scene.state}`, alt: "", width: 3840, height: 2160, sizes: "100vw" });
              const tall = getImageProps({ src: `/hero/tall-${scene.state}`, alt: "", width: 1600, height: 2600, sizes: "100vw" });
              return (
                <picture key={scene.state}>
                  <source media="(min-aspect-ratio: 1/1)" srcSet={wide.props.srcSet} sizes="100vw" />
                  <img
                    {...tall.props}
                    alt={scene.alt}
                    loading="eager"
                    fetchPriority={scene.priority}
                    className={scene.state === "on" ? "hero-power" : undefined}
                  />
                </picture>
              );
            })}
          </div>
          <div className="hero-content">
            {/* Wide windows: the sentence runs through the mark, which stands where the two halves meet. */}
            <h1 id="hero-title" className="hero-title">
              <span className="hero-half">
                <span className="hero-word">Where </span>
                <span className="hero-word">hardware </span>
              </span>
              <span className="hero-half">
                <span className="hero-word">meets </span>
                <span className="hero-word">intelligence.</span>
              </span>
            </h1>
            <div className="hero-foot">
              <p>
                Dynvault brings hardware, IoT and software together to transform real-world challenges into meaningful
                technology solutions.
              </p>
              <div className="hero-actions">
                <Button asChild>
                  <a href="#products">
                    <ButtonParts icon={<ArrowDown />}>See our latest product</ButtonParts>
                  </a>
                </Button>
                <a href="#about" className="line-link">
                  About Dynvault
                </a>
              </div>
            </div>
          </div>
        </section>
      </div>
    </>
  );
}
