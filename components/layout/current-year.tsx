"use client";

import { useSyncExternalStore } from "react";

const subscribe = () => () => {};
const year = () => new Date().getFullYear();

/** The page is built once and served as a file, so the year is checked again in the browser. */
export function CurrentYear() {
  return <span suppressHydrationWarning>{useSyncExternalStore(subscribe, year, year)}</span>;
}
