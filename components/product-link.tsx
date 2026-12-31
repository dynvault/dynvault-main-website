"use client";

import { useEffect, type ComponentProps } from "react";
import { preconnect } from "react-dom";
import { shastra } from "@/lib/site";

/** Browsers drop a prefetched page after about five minutes. */
const LIFETIME = 4 * 60 * 1000;
let fetchedAt = -Infinity;

/** On these domains every project counts as a separate site, whatever its name. */
const HOSTING_DOMAINS = ["pages.dev", "workers.dev", "vercel.app"];

/** Browsers only open another site completely in advance when both share a parent domain. */
function sharesDomain() {
  const parent = new URL(shastra.url).hostname.split(".").slice(1).join(".");
  if (!parent.includes(".") || HOSTING_DOMAINS.includes(parent)) return false;
  return location.hostname === parent || location.hostname.endsWith(`.${parent}`);
}

/**
 * Asks the browser to get SHASTRA ready now. On a shared parent domain the whole site is opened in the
 * background, 3D model included, and a click just shows it. Otherwise only its page can be fetched ahead.
 * Browsers without speculation rules ignore this and open the link as usual.
 */
function fetchProductPage() {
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

export function ProductLink(props: Omit<ComponentProps<"a">, "href">) {
  return <a {...props} href={shastra.url} onPointerEnter={onIntent} onFocus={onIntent} onTouchStart={onIntent} />;
}
