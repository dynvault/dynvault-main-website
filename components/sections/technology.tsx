import Image from "next/image";
import type { CSSProperties } from "react";

/**
 * One device and its digital twin, taken apart together. Every part is a transparent picture from the same
 * orthographic camera (assets/scenes/layers.py), so sliding it along the assembly axis is geometrically exact.
 * `rest` is where a part sits in the closed device, `open` where it sits once taken apart.
 */
const parts = [
  { name: "shell", rest: 0, open: 2.32 },
  { name: "glass", rest: 0, open: 0.775 },
  { name: "board", rest: -0.1, open: -0.775 },
  { name: "case", rest: 0, open: -2.32 },
];

/** Screw holes in the pictures; the guide lines run through them. */
const screws = [
  [517, 263],
  [702, 304],
  [517, 1263],
  [983, 1433],
  [1006, 1037],
];
/** One step along the assembly axis, in picture pixels. */
const AXIS = [-283.1, 77.3];
const REACH = 3.88;

function Device({ kind, alt }: { kind: "real" | "data"; alt: string }) {
  return (
    <div className={`twin-device twin-${kind}`} role="img" aria-label={alt}>
      <div className="twin-guides">
        <svg viewBox="0 0 1500 1700" aria-hidden focusable="false">
          {screws.map(([x, y]) => (
            <line
              key={`${x}-${y}`}
              x1={x + AXIS[0] * REACH}
              y1={y + AXIS[1] * REACH}
              x2={x - AXIS[0] * REACH}
              y2={y - AXIS[1] * REACH}
            />
          ))}
        </svg>
        {[0, 2, 4].map((screw, index) => (
          <span
            key={screw}
            className="twin-pulse"
            style={
              {
                left: `${screws[screw][0] / 15}%`,
                top: `${screws[screw][1] / 17}%`,
                animationDelay: `${index * -1.7}s`,
              } as CSSProperties
            }
          />
        ))}
      </div>
      {parts.map((part, index) => (
        <Image
          key={part.name}
          src={`/technology/${kind}-${part.name}`}
          alt=""
          width={1500}
          height={1700}
          sizes="(min-aspect-ratio: 1/1) 45vw, 95vw"
          style={{ zIndex: parts.length - index, "--rest": part.rest, "--open": part.open } as CSSProperties}
        />
      ))}
    </div>
  );
}

export function Technology() {
  return (
    <section id="technology" className="twin" aria-labelledby="technology-title">
      <div className="twin-track">
        <div className="twin-pin">
          <div className="twin-text">
            <h2 id="technology-title">Technology that connects the physical and digital worlds.</h2>
            <p>
              Everything we design lives twice: once as an object you can hold, and once as information you can use. We
              build both sides together, so they always agree.
            </p>
          </div>
          <div className="twin-stage">
            <div className="twin-dark" />
            <Device
              kind="real"
              alt="A Dynvault device taken apart: metal shell, glass key, circuit board and inner case with battery and coil"
            />
            <Device kind="data" alt="The same four parts drawn as lines and points of light, in the same order" />
            <p className="twin-caption twin-caption-real" aria-hidden>
              An object you can hold
            </p>
            <p className="twin-caption twin-caption-data" aria-hidden>
              Information you can use
            </p>
          </div>
        </div>
      </div>
    </section>
  );
}
