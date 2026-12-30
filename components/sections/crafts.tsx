import Image from "next/image";
import type { CSSProperties } from "react";

/** `crop` is where each craft's objects sit in the wide picture, for the single crops used on phones. */
const crafts = [
  {
    title: "Connected hardware",
    text: "Circuit boards, batteries, antennas and the shells that protect them, designed together as one object.",
    crop: "0%",
    alt: "Circuit board, battery, copper antenna, bark-toned cap and seal of a SHASTRA tracker",
  },
  {
    title: "Intelligent IoT systems",
    text: "Many small devices that behave like one, and keep talking when the site is large and remote.",
    crop: "35%",
    alt: "SHASTRA sub-gateway with a solar panel, two antennas and a bark-textured body",
  },
  {
    title: "Software engineering",
    text: "The part people touch every day. Clear enough to understand at a glance, quick enough to trust.",
    crop: "70%",
    alt: "Phone showing the SHASTRA app home screen",
  },
  {
    title: "Product innovation",
    text: "An idea becomes a drawing, then a part in the hand, changed as many times as it takes to be right.",
    crop: "100%",
    alt: "Finished SHASTRA tracker lying on a pencil drawing of itself, with a pencil beside it",
  },
];

export function Crafts() {
  return (
    <section id="crafts" className="crafts" aria-labelledby="crafts-title">
      <div className="shell crafts-intro">
        <h2 id="crafts-title" className="display reveal">
          Four crafts, one way of thinking.
        </h2>
        <p className="body-copy reveal">
          Every product we make brings all four to the same table, from the first pencil line to the finished part.
        </p>
      </div>
      <div className="table">
        <div className="table-photo">
          <Image
            src="/crafts/table"
            alt="Workbench seen from above with SHASTRA parts: circuit board, battery and antenna; a solar sub-gateway; a phone running the app; and a finished tracker on a pencil drawing"
            fill
            sizes="100vw"
          />
        </div>
        <ul className="table-crafts">
          {crafts.map((craft) => (
            <li key={craft.title} style={{ "--crop": craft.crop } as CSSProperties}>
              <div className="table-crop">
                <Image src="/crafts/table" alt={craft.alt} fill sizes="200vw" />
              </div>
              <h3>{craft.title}</h3>
              <p>{craft.text}</p>
            </li>
          ))}
        </ul>
      </div>
    </section>
  );
}
