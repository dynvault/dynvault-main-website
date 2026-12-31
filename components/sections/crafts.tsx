import Image from "next/image";

const crafts = [
  {
    image: "board",
    title: "Connected hardware",
    text: "Circuit boards, sensors and enclosures designed as one object.",
    alt: "The Dynvault mark made as a circuit board with gold traces, chips and a blue key piece",
    tone: "dark",
  },
  {
    image: "pins",
    title: "Intelligent IoT systems",
    text: "Many small devices that behave like one, however far apart they are.",
    alt: "The Dynvault mark formed by hundreds of lit pins rising together out of a field of blue ones",
    tone: "dark",
  },
  {
    image: "glass",
    title: "Software engineering",
    text: "The layer people touch, built to be clear, fast and calm.",
    alt: "The Dynvault mark in four floating layers of glass, each carrying lines of code",
    tone: "light",
  },
  {
    image: "wood",
    title: "Product innovation",
    text: "From first shape to finished form, refined at every step.",
    alt: "The Dynvault mark cut from layered wood with a blue glass key, wood shavings and a pencil around it",
    tone: "light",
  },
];

/** One shape in four materials. */
export function Crafts() {
  return (
    <section id="crafts" className="crafts" aria-labelledby="crafts-title">
      <div className="shell crafts-intro">
        <h2 id="crafts-title" className="display reveal">
          Four crafts, one way of thinking.
        </h2>
        <p className="body-copy reveal">
          A good product needs all of them at the same table, from the first sketch to the finished thing.
        </p>
      </div>
      <ul className="craft-grid">
        {crafts.map((craft) => (
          <li key={craft.image} className="craft" data-tone={craft.tone}>
            <Image src={`/crafts/${craft.image}`} alt={craft.alt} fill sizes="(min-width: 64rem) 62vw, 130vw" />
            <div className="craft-text">
              <h3>{craft.title}</h3>
              <p>{craft.text}</p>
            </div>
          </li>
        ))}
      </ul>
    </section>
  );
}
