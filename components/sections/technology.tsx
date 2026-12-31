import { getImageProps } from "next/image";

/** The same mark from the same camera: solid, then as points of data. Scrolling sweeps from one to the other. */
function Side({ name, alt }: { name: "solid" | "data"; alt: string }) {
  const wide = getImageProps({ src: `/technology/${name}-wide`, alt: "", width: 2880, height: 1620, sizes: "100vw" });
  const tall = getImageProps({ src: `/technology/${name}-tall`, alt: "", width: 1600, height: 2600, sizes: "100vw" });
  return (
    <picture className={`twin-side twin-${name}`}>
      <source media="(min-aspect-ratio: 1/1)" srcSet={wide.props.srcSet} sizes="100vw" />
      <img {...tall.props} alt={alt} />
    </picture>
  );
}

export function Technology() {
  return (
    <section id="technology" className="twin" aria-labelledby="technology-title">
      <div className="twin-stage">
        <Side name="solid" alt="The Dynvault mark as a solid metal object" />
        <Side name="data" alt="The same mark drawn in thousands of points of light" />
        <span className="twin-line" aria-hidden />
        <div className="twin-text">
          <h2 id="technology-title">
            Technology that connects the <span className="twin-physical">physical</span> and{" "}
            <span className="twin-digital">digital</span> worlds.
          </h2>
          <p>
            Everything we design lives twice: once as an object you can hold, and once as information you can use. We
            build both sides together, so they always agree.
          </p>
        </div>
      </div>
    </section>
  );
}
