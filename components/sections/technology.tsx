import { getImageProps } from "next/image";

/** One signal, followed from the tree to the phone. Facts match the SHASTRA website. */
const frames = [
  {
    image: "trunk",
    kind: "Hardware",
    title: "It starts inside a tree.",
    text: "A small tracker sits in the trunk under a cap the colour of bark. Every minute it sends a heartbeat to say all is well.",
    alt: "SHASTRA tracker part-way into a tree trunk, its bark-toned cap lit by low sun",
  },
  {
    image: "gateway",
    kind: "Connected systems",
    title: "It crosses the farm by radio.",
    text: "A solar-powered gateway high above the trees listens for every heartbeat and passes it on. No phone signal is needed at the tree.",
    alt: "SHASTRA gateway seen from below against a dusk sky: solar panel, antennas and camera on a steel mast",
  },
  {
    image: "phone",
    kind: "Software",
    title: "It ends in your hand.",
    text: "The app puts every tree on one map. If something is wrong, the owner’s phone knows about it.",
    alt: "Phone showing the SHASTRA farm map with trees and gateway marked on a satellite picture",
  },
] as const;

export function Technology() {
  return (
    <section id="technology" className="signal" aria-labelledby="technology-title">
      <div className="signal-intro shell">
        <h2 id="technology-title" className="display reveal">
          Technology that connects the physical and digital worlds.
        </h2>
        <p className="signal-lead reveal">
          That is easier to show than to say. Here is one signal from SHASTRA, from the moment it leaves a tree to the
          moment it reaches a person.
        </p>
      </div>
      <ol className="signal-frames">
        {frames.map((frame) => {
          const wide = getImageProps({ src: `/signal/${frame.image}-wide`, alt: "", width: 3840, height: 2160, sizes: "100vw" });
          const tall = getImageProps({ src: `/signal/${frame.image}-tall`, alt: "", width: 1600, height: 2600, sizes: "100vw" });
          return (
            <li key={frame.image} className="signal-frame">
              <picture>
                <source media="(min-aspect-ratio: 1/1)" srcSet={wide.props.srcSet} sizes="100vw" />
                <img {...tall.props} alt={frame.alt} />
              </picture>
              <div className="signal-text shell">
                <p className="signal-kind">{frame.kind}</p>
                <h3>{frame.title}</h3>
                <p className="signal-copy">{frame.text}</p>
              </div>
            </li>
          );
        })}
      </ol>
    </section>
  );
}
