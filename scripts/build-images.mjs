/**
 * Turns the masters in assets/images into ready-to-serve AVIF files.
 *
 *   npm run images
 *
 * Every size is made here, ahead of time, so no visitor waits for an image to
 * be converted. File names carry a hash of the master, so browsers and CDNs
 * can keep them forever and still pick up a changed picture at once.
 */
import { createHash } from "node:crypto";
import { mkdir, readdir, readFile, rename, rm, writeFile } from "node:fs/promises";
import path from "node:path";
import sharp from "sharp";

const SOURCE = "assets/images";
const OUTPUT = "public/media";
/** Keep in step with images.deviceSizes and images.imageSizes in next.config.ts. */
const WIDTHS = [384, 640, 828, 1200, 1600, 2048, 2560, 3840];

/** Bump when changing encoder settings, so the file names change too. */
const SETTINGS = "1";
const qualityFor = (id) => (id.startsWith("hero/") ? 70 : id.startsWith("brand/") ? 85 : 64);

const files = (await readdir(SOURCE, { recursive: true })).filter((file) => /\.(webp|png)$/.test(file)).sort();
const manifest = {};

/** Unchanged pictures are kept; files no longer needed are removed at the end. */
const existing = new Set(
  (await readdir(OUTPUT, { recursive: true }).catch(() => []))
    .filter((file) => file.endsWith(".avif"))
    .map((file) => file.split(path.sep).join("/")),
);
const current = new Set();

for (const file of files) {
  const id = file.split(path.sep).join("/").replace(/\.\w+$/, "");
  const master = await readFile(path.join(SOURCE, file));
  const { width } = await sharp(master).metadata();
  const hash = createHash("sha256").update(master).update(SETTINGS).digest("hex").slice(0, 8);
  const widths = [...new Set(WIDTHS.map((size) => Math.min(size, width)))];

  await mkdir(path.join(OUTPUT, path.dirname(id)), { recursive: true });
  let made = 0;
  await Promise.all(
    widths.map(async (size) => {
      const name = `${id}.${hash}.${size}.avif`;
      current.add(name);
      if (existing.has(name)) return;
      // Write under another name first, so an interrupted run leaves no half-written picture.
      const target = path.join(OUTPUT, name);
      await sharp(master)
        .resize({ width: size, kernel: "lanczos3" })
        .avif({ quality: qualityFor(id), effort: 4, chromaSubsampling: "4:4:4" })
        .toFile(`${target}.part`);
      await rename(`${target}.part`, target);
      made += 1;
    }),
  );
  manifest[id] = { hash, widths };
  console.log(`${id}: ${made ? `${made} new files` : "unchanged"}`);
}

for (const name of existing) if (!current.has(name)) await rm(path.join(OUTPUT, name));

await writeFile("lib/images.json", `${JSON.stringify(manifest, null, 2)}\n`);
