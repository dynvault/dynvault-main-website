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
| `components/technology-stack.tsx` | The four plates that move as you scroll |
| `components/craft-gallery.tsx` | The four opening panels (stacking cards on phones) |
| `components/product-link.tsx` | Every link to SHASTRA |
| `assets/` | Original brand files, untouched, plus `scenes/` (below) |

## Design system

- **Colour:** white and ink (`#080b12`) carry the page; sky (`#78b9f2`) and the logo blue are accents.
- **Shape:** corners are square except one large one, taken from the blue piece in the logo.
- **Motion:** entrances and scroll effects are CSS and only add movement. Without support for scroll
  timelines, or with reduced motion on, all content is simply visible.

## Images

- `images/hero`, `images/stack`, `images/crafts`: original renders of the Dynvault mark and the four fields.
  The mark is modelled from measurements of `assets/icon-512.png`. They are illustrations, not client work.
- `images/shastra/tracker-cutaway.webp`: official still from the SHASTRA website project.

The hero has two versions of each scene, lights off and lights on; the page fades from one to the other.

To change a scene, edit the scripts in `assets/scenes` and render with Blender 4.5:

```bash
blender -b -P assets/scenes/hero.py   -- wide 1 "$PWD/wide-on.png" 0.95 90   # wide|tall, lights 1|0
blender -b -P assets/scenes/layers.py -- hardware "$PWD/out.png" 0.85 60     # world|hardware|network|software
blender -b -P assets/scenes/world.py  -- product "$PWD/out.png" 1 70         # hardware|network|software|product
```

## The link to SHASTRA

It is a normal link in the same tab. The page sends a DNS hint on load. On hover, focus or touch it
opens the connection, and browsers with speculation rules (Chromium) also prefetch the SHASTRA document.
Nothing is downloaded from SHASTRA before that.
