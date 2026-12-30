"use client";

import type { ComponentProps } from "react";
import { preconnect } from "react-dom";
import { shastra } from "@/lib/site";

const warmUp = () => preconnect(shastra.origin);

/**
 * Plain link to the SHASTRA website. The connection is opened on intent
 * (hover, focus or touch), so it never competes with this page's own loading.
 */
export function ProductLink(props: Omit<ComponentProps<"a">, "href">) {
  return <a {...props} href={shastra.url} onPointerEnter={warmUp} onFocus={warmUp} onTouchStart={warmUp} />;
}
