"use client";

import Image from "next/image";
import { useEffect, useRef, useState } from "react";

const steps = [
  {
    id: "hardware",
    title: "Hardware",
    text: "It starts with something you can hold. We design the boards, sensors and enclosures, and shape them for the place they will live.",
  },
  {
    id: "network",
    title: "Connected IoT systems",
    text: "Then we give it a voice. Devices find each other, share what they sense and carry it from the field to the cloud.",
  },
  {
    id: "software",
    title: "Intelligent software",
    text: "Signals become something people can use. One clear screen, one useful answer, at the moment it matters.",
  },
  {
    id: "world",
    title: "Real-world applications",
    text: "Put together, it is one system working quietly on a real problem. That is the only place it counts.",
  },
] as const;

/** Bottom to top, which is also the painting order. */
const layers = ["world", "hardware", "network", "software"] as const;

/**
 * Four plates drawn from one camera. The step being read decides which plate
 * is lit; at the last step they close up into a single system.
 */
export function TechnologyStack() {
  const [active, setActive] = useState<(typeof steps)[number]["id"]>("hardware");
  const list = useRef<HTMLOListElement>(null);

  useEffect(() => {
    const observer = new IntersectionObserver(
      (entries) => {
        for (const entry of entries) {
          const id = (entry.target as HTMLElement).dataset.step;
          const step = steps.find((candidate) => candidate.id === id);
          if (entry.isIntersecting && step) setActive(step.id);
        }
      },
      { rootMargin: "-58% 0px -41% 0px" },
    );
    list.current?.querySelectorAll("[data-step]").forEach((item) => observer.observe(item));
    return () => observer.disconnect();
  }, []);

  return (
    <div className="stack" data-active={active}>
      <div className="stack-stage" aria-hidden>
        <div className="stack-plates">
          {layers.map((layer) => (
            <div key={layer} className="stack-plate" data-layer={layer} data-lit={layer === active || active === "world"}>
              <Image
                src={`/images/stack/${layer}.webp`}
                alt=""
                width={1530}
                height={1275}
                sizes="(min-width: 64rem) 56vw, 92vw"
              />
              {layer !== "software" && <span className="stack-beam" />}
            </div>
          ))}
        </div>
      </div>
      <ol ref={list} className="stack-steps">
        {steps.map((step) => (
          <li key={step.id} data-step={step.id} data-current={step.id === active}>
            <h3>{step.title}</h3>
            <p>{step.text}</p>
          </li>
        ))}
      </ol>
    </div>
  );
}
