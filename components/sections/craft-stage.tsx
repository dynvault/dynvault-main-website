"use client";

import { type ReactNode, useEffect, useRef, useState } from "react";

type Craft = { image: string; title: string; text: string };

/**
 * Pinned logo with the four crafts under it. Scrolling moves through them, and
 * each title jumps to its own place. 0 is the logo in four strips, 1 to 4 are the crafts.
 */
export function CraftStage({ crafts, children }: { crafts: Craft[]; children: ReactNode }) {
  const stops = useRef<HTMLDivElement>(null);
  const [active, setActive] = useState(0);

  useEffect(() => {
    const items = Array.from(stops.current?.children ?? []);
    // The stop that crosses the top edge of the window is the current one.
    const observer = new IntersectionObserver(
      (entries) => {
        for (const entry of entries) if (entry.isIntersecting) setActive(items.indexOf(entry.target));
      },
      { rootMargin: "0px 0px -99% 0px" },
    );
    for (const item of items) observer.observe(item);
    return () => observer.disconnect();
  }, []);

  const goTo = (index: number) => {
    const stop = stops.current?.children[index];
    if (!stop) return;
    const { top, height } = stop.getBoundingClientRect();
    window.scrollTo({ top: window.scrollY + top + height * 0.4 });
  };

  return (
    <div className="craft-track">
      <div ref={stops} className="craft-stops" aria-hidden>
        {[0, 1, 2, 3, 4].map((stop) => (
          <div key={stop} />
        ))}
      </div>
      <div className="craft-stage" data-active={active}>
        <div className="craft-view">
          <div className="craft-logo">{children}</div>
        </div>
        <ul className="craft-list">
          {crafts.map((craft, index) => (
            <li key={craft.image} className="craft-item" data-current={active === index + 1 || undefined}>
              <h3>
                <button
                  type="button"
                  aria-current={active === index + 1 ? "step" : undefined}
                  onClick={() => goTo(index + 1)}
                >
                  {craft.title}
                </button>
              </h3>
              <div className="craft-text">
                <p>{craft.text}</p>
              </div>
            </li>
          ))}
        </ul>
      </div>
    </div>
  );
}
