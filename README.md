# Dynvault main website

Next.js (App Router), React, strict TypeScript, Tailwind CSS, shadcn-style components on Radix UI. Motion is plain CSS.

```bash
npm install
npm run dev        # http://localhost:3000
npm run lint
npm run typecheck
npm run build && npm start
```

`npm start` serves the finished build with Cloudflare's own local server, including `public/_headers`.

## Hosting on Cloudflare Pages

The build writes plain files to `out` (`output: "export"` in `next.config.ts`), which is what Cloudflare Pages serves.

| Setting in Cloudflare | Value |
| --- | --- |
| Framework preset | Next.js (Static HTML Export) |
| Build command | `npx next build` |
| Build output directory | `out` |
| Variable `NEXT_PUBLIC_SITE_URL` | Optional: replaces the production address, `https://dynvault.in`, used for canonical and share links |
| Variable `NEXT_PUBLIC_SHASTRA_URL` | Optional: replaces SHASTRA's address, `https://shastra.dynvault.in/` |

Both variables are read during the build, so deploy again after changing them. `.nvmrc` sets the Node version and
`public/_headers` the response headers. There is no server: features that need one (Next's `headers()`, server actions,
Cache Components, on-demand image resizing) do not work here. Check the contact details in `lib/site.ts` before going live.

## Where things are

| Path | What |
| --- | --- |
| `lib/site.ts` | Company name, email, LinkedIn, SHASTRA address, navigation |
| `app/globals.css` | Colours, type, shapes, responsive layout and CSS motion |
| `components/sections/` | One file per homepage section |
| `components/layout/nav-links.tsx` | Floating nav links and the marker that follows the current section |
| `components/product-link.tsx` | Every link to SHASTRA, and the loading of SHASTRA in advance |
| `assets/` | Original brand files, untouched, plus `scenes/` (below) |

## Design system

- **Colour:** the brand palette in `dynvault-assets/DYNVAULT_Colour_Palette_Complete.pdf` (owner's decision, 2027-01-02). White, Ink
  (`#1e1f2b`) and Onyx (`#1e2124`) carry the page, Cornflower (`#4e8af7`) is the accent, and its lighter tints appear in gradients only.
  The names are at the top of `app/globals.css`; do not use other values. Pictures follow it too: run a new picture
  through `assets/scenes/brandblue.py` once, so its blues get the Cornflower hue.
- **Buttons:** a white body and a blue key, slightly apart, that lock together on hover, focus and press.
- **Motion:** entrances and scroll effects are CSS and only add movement. Without support for scroll
  timelines, or with reduced motion on, all content is simply visible.

## Images

Masters live in `assets/images`. `npm run images` turns them into AVIF files in every size the page needs
(`public/media`) and writes `lib/images.json`. The results are part of the project, so the site never
converts an image while a visitor waits. File names change with the picture, so browsers may keep them for a year.

To replace a picture, put the new master in `assets/images` under the same name and run `npm run images`.
In code, an image is named by its path without the ending: `src="/hero/wide"`.

- `hero`, `crafts`: original renders of the Dynvault mark, modelled from measurements of `assets/icon-512.png`.
- `technology`: the parts of the Dynvault device (`real-*`) and their digital twins (`data-*`), modelled for this page. It is
  an illustration, not a product for sale. All eight share one orthographic camera, so the page can slide them along the
  assembly axis (`AXIS` in `components/sections/technology.tsx`).
- `shastra/tracker-cutaway`: cut from the official 4K still in the SHASTRA project, with its green circuit board turned blue by
  `assets/scenes/blue.py` (owner's decision, 2027-01-01). The official still itself is unchanged.
- The blue circuit boards in `hero`, `crafts/board` and `technology/*-board` all come from `assets/scenes/pcb.py`. It lays out
  the parts, routes the tracks and draws the board; `real-board` and `data-board` share one layout, so always render both.

The tree, gateway, phone and SHASTRA homepage pictures from an earlier version are kept in `assets/archive/shastra-scenes`.
They are not part of the site.

SHASTRA is only presented in the product section. The other sections are about Dynvault.

To change a scene, edit the scripts in `assets/scenes` and render with Blender 4.5:

```bash
blender -b -P assets/scenes/layers.py -- shell "$PWD/out.png" 1 140   # shell|glass|board|case, d-shell|d-glass|d-board|d-case
blender -b -P assets/scenes/marks.py -- hero wide "$PWD/out.png" 1 90      # hero|board|pins|glass|wood|plate, wide|tall
blender -b -P assets/scenes/products.py -- table wide "$PWD/out.png" 1 90   # trunk|table|bench|phone, wide|tall
```

The four craft pictures (`board`, `pins`, `glass`, `wood`) must share one camera, because the page lines strips of them up
as one logo. Render them and `plate` (the empty set) into one folder, then run `python3 assets/scenes/clean.py folder/` to
turn the background pure white.

The hero and `real-board` get a colour finish after rendering:

```bash
python3 assets/scenes/grade.py wide.png assets/images/hero/wide.webp 1.6 1.06 1
python3 assets/scenes/grade.py tall.png assets/images/hero/tall.webp 1.5 1.04 9
python3 assets/scenes/grade.py board.png assets/images/technology/real-board.webp 1.2 1 0
```

## The link to SHASTRA

Soon after this page has loaded, `components/product-link.tsx` asks the browser to get SHASTRA ready. How much a browser
may load depends on the two addresses:

- **Same parent domain** (`example.com` and `shastra.example.com`): Chrome and Edge open the whole SHASTRA site in the
  background, 3D model included, and a click shows it. SHASTRA must send the header
  `Supports-Loading-Mode: credentialed-prerender`. The two can be separate Cloudflare Pages projects.
- **Different domains**, which includes any two `*.pages.dev` or `*.vercel.app` addresses: only the SHASTRA page itself
  (about 21 KB) is fetched. Styles, scripts and 3D models load after the click.

Safari and Firefox cannot do this. On a shared parent domain they fetch SHASTRA's files into the cache instead, 3D included on
large screens, from the list its build writes (`/preload.json`).

### Crossing over

A click on any link to SHASTRA lets the SHASTRA mark leave the button, grow in the background and slide to the place it has in
SHASTRA's hero, while this page slides away; then the page changes and SHASTRA carries on from the same picture. This half is `lib/cross-over.ts` and "Crossing over" in
`app/globals.css`, the other is `src/lib/arrival.ts` in the SHASTRA project. Both hold the same place, size and ground, so
change them together, and publish both sites together. With reduced motion, or in a new tab, the link simply opens.

To try it locally, build this site with `NEXT_PUBLIC_SHASTRA_URL=http://shastra.dyn.localhost:3000/`, serve SHASTRA on port
3000 and open this site at `http://dyn.localhost:<port>/`. Build again without the variable afterwards.
