import { SHASTRA_MARK } from "@/components/shastra-mark";

/**
 * The way to SHASTRA. Only the mark travels: it leaves the pressed button, grows in the background along one
 * curve and slides to the exact place it has in SHASTRA's hero, while this page slides away and its ground
 * melts into SHASTRA's. Then the page changes: SHASTRA opens on this same picture (src/lib/arrival.ts there)
 * and slides its content in. The place and the ground are in globals.css under "Crossing over"; keep them in
 * step with HeroStory.module.css of the SHASTRA site.
 */
const DURATION = 1150;
/** If the next page has not come after this long (no connection), this page is given back. */
const GIVE_UP = 8000;
const STEPS = 48;

let crossing = false;

const ease = (t: number) => (t < 0.5 ? 4 * t ** 3 : 1 - (2 - 2 * t) ** 3 / 2);

export function crossOver(link: HTMLAnchorElement) {
  if (crossing) return;
  crossing = true;

  const icon = link.querySelector("svg");
  const start = (icon ?? link).getBoundingClientRect();

  const layer = document.createElement("div");
  layer.className = "crossing";
  layer.innerHTML =
    `<div class="crossing-ground"></div>` +
    `<svg class="crossing-mark" viewBox="${SHASTRA_MARK.viewBox}" aria-hidden="true"><path fill="currentColor" d="${SHASTRA_MARK.path}"/></svg>`;
  document.body.append(layer);
  const [ground, mark] = layer.children;
  const { clientWidth: width, clientHeight: height } = layer;

  // One curve: out of the button, round through the left of the window, and sideways into place.
  const end = mark.getBoundingClientRect();
  const from = { x: start.left + start.width / 2, y: start.top + start.height / 2, size: start.height / end.height };
  const to = { x: end.left + end.width / 2, y: end.top + end.height / 2 };
  const bend = { x: Math.min(from.x, to.x) - width * 0.5, y: to.y + height * 0.12 };
  const path = Array.from({ length: STEPS + 1 }, (_, step) => {
    const t = ease(step / STEPS);
    const along = (a: number, b: number, c: number) => (1 - t) ** 2 * a + 2 * t * (1 - t) * b + t ** 2 * c;
    // Big early, past its final size on the way, and settling as it arrives.
    const size = from.size ** ((1 - t) ** 1.9) * (1 + 0.6 * Math.sin(Math.PI * t) * t);
    return {
      transform: `translate(${along(from.x, bend.x, to.x) - to.x}px, ${along(from.y, bend.y, to.y) - to.y}px) scale(${size})`,
    };
  });
  const flight = mark.animate(path, { duration: DURATION, fill: "backwards" });
  // Ink on the button; then white and, in the end, as quiet as the mark in SHASTRA's hero.
  mark.animate(
    [{ color: "#1e1f2b", offset: 0 }, { color: "#1e1f2b", offset: 0.12 }, { color: "rgb(255 255 255 / 0.8)", offset: 0.42 }, {}],
    { duration: DURATION, fill: "backwards" },
  );

  ground.animate({ opacity: [0, 1] }, { duration: DURATION * 0.48, delay: DURATION * 0.08, easing: "ease-in-out", fill: "backwards" });
  const page = [...document.querySelectorAll<HTMLElement>("#main, .footer, .site-header, .sheet")].map((part) =>
    part.animate(
      { translate: ["0px 0px", `${-width * 0.16}px 0px`] },
      { duration: DURATION * 0.55, delay: DURATION * 0.12, easing: "cubic-bezier(0.6, 0, 0.7, 0.6)", fill: "forwards" },
    ),
  );
  // What the sliding page uncovers at its edge is already SHASTRA's ground.
  document.body.style.background = "var(--pale-blue)";
  // The mark has left its button.
  if (icon) icon.style.visibility = "hidden";

  const giveBack = () => {
    layer.remove();
    for (const slide of page) slide.cancel();
    document.body.style.background = "";
    if (icon) icon.style.visibility = "";
    crossing = false;
  };
  // Back from SHASTRA: the browser shows this page as it was left.
  window.addEventListener("pagehide", () => window.addEventListener("pageshow", giveBack, { once: true }), { once: true });
  window.setTimeout(giveBack, DURATION + GIVE_UP);
  const go = () => window.location.assign(link.href);
  flight.finished.then(go, go);
}
