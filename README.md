# Dynvault website

Next.js (App Router), React, strict TypeScript, Tailwind CSS, shadcn-style components on Radix UI. Motion is plain CSS.

```bash
npm install
npm run dev        # http://localhost:3000
npm run lint
npm run typecheck
npm run build && npm start
```

## Before going live

- Set `NEXT_PUBLIC_SITE_URL` to the production address (used for canonical and share links).
- Check the contact details and links in `lib/site.ts`.

## Where things are

| Path | What |
| --- | --- |
| `lib/site.ts` | Company name, email, LinkedIn, SHASTRA address, navigation |
| `app/globals.css` | Colours, type, shapes, responsive layout and CSS motion |
| `components/sections/` | One file per homepage section |
| `components/layout/nav-links.tsx` | Floating nav links and the marker that follows the current section |
| `components/product-link.tsx` | Every link to SHASTRA, and the prefetch that makes it open faster |
| `assets/` | Original brand files, untouched, plus `scenes/` (below) |

## Design system

- **Colour:** white and ink (`#080b12`) carry the page; sky (`#78b9f2`) and the logo blue are accents.
- **Buttons:** a white body and a blue key, slightly apart, that lock together on hover, focus and press.
- **Motion:** entrances and scroll effects are CSS and only add movement. Without support for scroll
  timelines, or with reduced motion on, all content is simply visible.

## Images

Masters live in `assets/images`. `npm run images` turns them into AVIF files in every size the page needs
(`public/media`) and writes `lib/images.json`. The results are part of the project, so the site never
converts an image while a visitor waits. File names change with the picture, so browsers may keep them for a year.

To replace a picture, put the new master in `assets/images` under the same name and run `npm run images`.
In code, an image is named by its path without the ending: `src="/hero/wide-on"`.

- `hero`, `about`: original renders of the Dynvault mark, modelled from measurements of `assets/icon-512.png`.
- `signal`, `crafts`: renders of the official SHASTRA tracker model (`shastra/tracker.glb`) and stills, with the
  app screens and CC0 bark textures from the SHASTRA website project. They are product renders, not photographs.
- `shastra/tracker-cutaway`: cut from the official 4K still in the SHASTRA project.

The hero has two versions of each scene, lights off and lights on; the page fades from one to the other.

To change a scene, edit the scripts in `assets/scenes` and render with Blender 4.5:

```bash
blender -b -P assets/scenes/hero.py   -- wide 1 "$PWD/out.png" 1 110          # wide|tall|chip, lights 1|0
blender -b -P assets/scenes/products.py -- table wide "$PWD/out.png" 1 90   # trunk|table|bench|phone, wide|tall
```

## The link to SHASTRA

A second after this page has loaded, `components/product-link.tsx` asks the browser to fetch the SHASTRA page (about
21 KB), so a click opens it from memory. It is refreshed on hover once it is a few minutes old. Chrome and Edge support
this; other browsers open the link normally.

A site may only prefetch another site's page, not its styles, scripts or 3D models. Those still load after the click.
