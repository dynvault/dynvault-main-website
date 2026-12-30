import type { ImageLoaderProps } from "next/image";
import manifest from "./images.json";

type Entry = { hash: string; widths: number[] };

/** Maps an image id such as "hero/wide-on" to the closest file made by scripts/build-images.mjs. */
export default function imageLoader({ src, width }: ImageLoaderProps): string {
  const entry = (manifest as Record<string, Entry>)[src.replace(/^\//, "")];
  if (!entry) throw new Error(`Unknown image "${src}". Add it to assets/images and run "npm run images".`);
  const size = entry.widths.find((candidate) => candidate >= width) ?? entry.widths[entry.widths.length - 1];
  return `/media${src}.${entry.hash}.${size}.avif`;
}
