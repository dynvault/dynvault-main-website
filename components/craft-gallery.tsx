"use client";

import Image from "next/image";
import { useState, type CSSProperties } from "react";

/** Original illustrations of the four fields we work in. They do not depict client projects. */
const crafts = [
  {
    title: "Connected hardware",
    text: "Circuit boards, sensors and enclosures designed as one object.",
    image: "hardware",
    alt: "Close view of a processor marked with the Dynvault key piece, light running along its traces",
    focus: "46%",
    tone: "dark",
  },
  {
    title: "Intelligent IoT systems",
    text: "Many small devices that behave like one, however far apart they are.",
    image: "network",
    alt: "Night landscape of terraced hills dotted with small beacons linked by arcs of light",
    focus: "41%",
    tone: "dark",
  },
  {
    title: "Software engineering",
    text: "The layer people touch, built to be clear, fast and calm.",
    image: "software",
    alt: "Three floating panels of code in sky blue, black and white",
    focus: "60%",
    tone: "light",
  },
  {
    title: "Product innovation",
    text: "From wireframe to rough model to finished form, refined at every step.",
    image: "product",
    alt: "The Dynvault mark in four stages, from wireframe to finished product",
    focus: "76%",
    tone: "light",
  },
] as const;

/** Wide screens: one panel opens at a time. Small screens: cards that stack as you scroll. */
export function CraftGallery() {
  const [active, setActive] = useState(0);

  return (
    <ul className="craft-list">
      {crafts.map((craft, index) => (
        <li
          key={craft.title}
          className="craft"
          data-tone={craft.tone}
          data-active={index === active}
          style={{ "--index": index, "--focus": craft.focus } as CSSProperties}
          onPointerEnter={(event) => {
            if (event.pointerType === "mouse") setActive(index);
          }}
        >
          <Image
            src={`/images/crafts/${craft.image}.webp`}
            alt={craft.alt}
            fill
            sizes="(min-width: 64rem) 64vw, 120vw"
            quality={85}
          />
          <div className="craft-text">
            <h3>{craft.title}</h3>
            <p>{craft.text}</p>
          </div>
          <span className="craft-spine" aria-hidden>
            {craft.title}
          </span>
          <button
            type="button"
            className="craft-open"
            aria-label={`Show ${craft.title}`}
            aria-pressed={index === active}
            onClick={() => setActive(index)}
            onFocus={() => setActive(index)}
          />
        </li>
      ))}
    </ul>
  );
}
