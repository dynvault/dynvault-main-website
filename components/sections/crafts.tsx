import Image from "next/image";
import { CraftStage } from "@/components/sections/craft-stage";

const crafts = [
  {
    image: "board",
    title: "Connected hardware",
    text: "Circuit boards, sensors and enclosures designed as one object.",
    alt: "The Dynvault mark built as a circuit board with gold traces and chips on a dark metal case",
  },
  {
    image: "pins",
    title: "Intelligent IoT systems",
    text: "Many small devices that behave like one, however far apart they are.",
    alt: "The Dynvault mark formed by hundreds of blue-tipped pins standing together",
  },
  {
    image: "glass",
    title: "Software engineering",
    text: "The layer people touch, built to be clear, fast and calm.",
    alt: "The Dynvault mark in four floating layers of glass carrying lines of code",
  },
  {
    image: "wood",
    title: "Product innovation",
    text: "From first shape to finished form, refined at every step.",
    alt: "The Dynvault mark cut from layered wood with a blue glass key piece",
  },
];

/** One shape in four materials: first a strip of each, then each one whole. */
export function Crafts() {
  return (
    <section id="crafts" className="crafts" aria-labelledby="crafts-title">
      <div className="crafts-intro">
        <h2 id="crafts-title" className="reveal">
          Four crafts, one way of thinking.
        </h2>
        <p className="reveal">
          A good product needs all of them at the same table, from the first sketch to the finished thing.
        </p>
      </div>
      <CraftStage crafts={crafts.map(({ image, title, text }) => ({ image, title, text }))}>
        {crafts.map((craft) => (
          <Image
            key={craft.image}
            src={`/crafts/${craft.image}`}
            alt={craft.alt}
            width={2400}
            height={2000}
            sizes="(min-aspect-ratio: 1/1) 65vw, 150vw"
          />
        ))}
      </CraftStage>
    </section>
  );
}
