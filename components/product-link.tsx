"use client";

import { useEffect, type ComponentProps, type MouseEvent } from "react";
import { preconnect } from "react-dom";
import { crossOver } from "@/lib/cross-over";
import { shastra } from "@/lib/site";

/** Browsers drop a prefetched page after about five minutes. */
const LIFETIME = 4 * 60 * 1000;
let fetchedAt = -Infinity;

/** On these domains every project counts as a separate site, whatever its name. */
const HOSTING_DOMAINS = ["pages.dev", "workers.dev", "vercel.app"];

/** Browsers only share loaded files and pages between two sites on the same parent domain. */
function sharesDomain() {
  const parent = new URL(shastra.url).hostname.split(".").slice(1).join(".");
  if (!parent.includes(".") || HOSTING_DOMAINS.includes(parent)) return false;
  return location.hostname === parent || location.hostname.endsWith(`.${parent}`);
}

/** The same screens as IMMERSIVE_MEDIA on the SHASTRA site. */
const SCENE_SCREENS = "(min-width: 960px)";

let fetchedFiles = false;

/**
 * Safari and Firefox cannot open a page in the background. There, SHASTRA's own files are fetched into the
 * browser's cache instead, in the order it needs them, one after the other so this page stays smooth.
 * SHASTRA's build writes the list (scripts/write-preload-list.mjs there). Any failure only means a normal load.
 */
async function fetchProductFiles() {
  if (fetchedFiles || !sharesDomain()) return;
  fetchedFiles = true;
  const load = async (path: string) => {
    const response = await fetch(new URL(path, shastra.url), { credentials: "include", priority: "low" });
    if (!response.ok) throw new Error(path);
    return response;
  };
  try {
    const list: { page: string[]; poster: string; scene: string[] } = await (await load("/preload.json")).json();
    // Only screens that show the 3D scenes need them (lib/experience.ts there).
    const files = [...list.page, ...(window.matchMedia(SCENE_SCREENS).matches ? list.scene : [list.poster])];
    for (const file of files) await (await load(file)).arrayBuffer();
  } catch {
    // SHASTRA loads as usual after the click.
  }
}

/**
 * Asks the browser to get SHASTRA ready now. On a shared parent domain the whole site is opened in the
 * background, 3D model included, and a click just shows it. Otherwise only its page can be fetched ahead.
 * Browsers without speculation rules (Safari, Firefox) fetch its files instead.
 */
function fetchProductPage() {
  if (!HTMLScriptElement.supports?.("speculationrules")) {
    void fetchProductFiles();
    return;
  }
  const prerender = sharesDomain();
  // A site that is already open in the background stays ready; asking again would start it over.
  if (prerender && fetchedAt > 0) return;
  if (performance.now() - fetchedAt < LIFETIME) return;
  fetchedAt = performance.now();
  const rules = document.createElement("script");
  rules.type = "speculationrules";
  const rule = [{ urls: [shastra.url], eagerness: "immediate", referrer_policy: "strict-origin" }];
  rules.textContent = JSON.stringify(prerender ? { prerender: rule } : { prefetch: rule });
  document.querySelector("script[data-product-prefetch]")?.remove();
  rules.dataset.productPrefetch = "";
  document.head.append(rules);
}

const onIntent = () => {
  preconnect(shastra.origin);
  fetchProductPage();
};

/** Starts the fetch once this page has finished loading, so it never slows it down. */
export function ProductPrefetch() {
  useEffect(() => {
    let timer: ReturnType<typeof setTimeout>;
    const start = () => {
      timer = setTimeout(fetchProductPage, 600);
    };
    if (document.readyState === "complete") start();
    else window.addEventListener("load", start, { once: true });
    return () => {
      clearTimeout(timer);
      window.removeEventListener("load", start);
    };
  }, []);
  return null;
}

/** A plain click crosses over with the mark. New tabs, windows and reduced motion open the link as usual. */
function onClick(event: MouseEvent<HTMLAnchorElement>) {
  if (event.defaultPrevented || event.button !== 0) return;
  if (event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
  if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;
  event.preventDefault();
  onIntent();
  crossOver(event.currentTarget);
}

export function ProductLink(props: Omit<ComponentProps<"a">, "href" | "onClick">) {
  return (
    <a
      {...props}
      href={shastra.url}
      onClick={onClick}
      onPointerEnter={onIntent}
      onFocus={onIntent}
      onTouchStart={onIntent}
    />
  );
}
