"use client";

import { useEffect, type ComponentProps } from "react";
import { preconnect } from "react-dom";
import { shastra } from "@/lib/site";

/** Browsers drop a prefetched page after about five minutes. */
const LIFETIME = 4 * 60 * 1000;
let fetchedAt = -Infinity;

/**
 * Asks the browser to fetch the SHASTRA page now, so a click opens it from
 * memory. Browsers without speculation rules ignore this and open the link as usual.
 */
function fetchProductPage() {
  if (performance.now() - fetchedAt < LIFETIME) return;
  fetchedAt = performance.now();
  const rules = document.createElement("script");
  rules.type = "speculationrules";
  rules.textContent = JSON.stringify({
    prefetch: [{ urls: [shastra.url], eagerness: "immediate", referrer_policy: "strict-origin" }],
  });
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
