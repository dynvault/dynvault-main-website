---
name: dynvault-web-design
description: Design and build Dynvault's premium, product-led technology company website. Use when creating, redesigning, reviewing, or optimizing the Dynvault corporate website in this repository.
---

# Dynvault Website Design & Engineering Skill

## Mission

Build a distinctive, world-class corporate website for **Dynvault**: a technology company working across physical hardware, IoT, connected products, and software.

The website must communicate that Dynvault turns real-world problems into thoughtfully engineered hardware-and-software solutions. It should feel credible to customers, partners, engineers, and potential collaborators.

This is an original brand experience. Use references for design principles, never copy another company's layout, assets, wording, or identity.

## Brand foundation

- Brand: Dynvault
- Core areas: Hardware, IoT, connected devices, software, intelligent systems, product engineering.
- Brand palette: Ink, Onyx, white, Cornflower blue and its tints (`dynvault-assets/DYNVAULT_Colour_Palette_Complete.pdf`).
- Suggested starting tokens (refine after checking the existing assets):
  - Cornflower (accent): `#4E8AF7`
  - Onyx and Midnight (dark sections): `#1E2124`, `#20262F`
  - Ink: `#1E1F2B`
  - White: `#FFFFFF`
  - Lavender mist (soft surface): `#F0EEFF`
  - Gradients only: `#2F5FC4`, `#7FA6FA`, `#9DBBFF`, `#B9CEFF`
- Do not make every section blue. Use white and near-black as the primary surfaces; use sky blue as a precise accent.
- Gradients should be subtle, atmospheric, and purposeful—not generic purple/blue AI blobs.
- Tone: confident, human, curious, engineering-led, clear, and ambitious. Avoid inflated claims and startup clichés.

## Content direction

Suggested company positioning (edit for clarity, do not invent facts):

**Headline idea:** "We turn ambitious ideas into things that work in the real world."

**About copy:**
"We're a team of like-minded thinkers, designers, and engineers who believe meaningful progress starts with solving real problems. We bring ideas, disciplines, hardware, and software together to create practical technology for the world around us."

Alternative short line:
"Different minds. One purpose: building technology that moves ideas forward."

Never claim team size, customer numbers, certifications, awards, partnerships, deployment counts, or performance results unless verified in repository content or explicitly supplied by the user.

## Required homepage sections (keep the initial scope focused)

Build these sections in this order:

1. **Hero**
   - Strong, memorable positioning statement.
   - Explain hardware + IoT + software in one concise supporting sentence.
   - Primary CTA: explore our products / view latest product.
   - Secondary CTA: learn about Dynvault / get in touch.
   - A striking, art-directed visual related to connected hardware, precision engineering, sensors, signals, or a physical product.
   - Prefer a real supplied asset from `assets/`. Inspect assets before using them.
   - If no suitable asset exists, create an elegant CSS/SVG composition or use a clearly temporary placeholder. Do not invent a fake Dynvault product.
   - Design for a compelling first viewport on desktop and mobile.

2. **About Dynvault**
   - Human, concise story about like-minded people bringing different skills together to solve practical problems.
   - Use editorial typography and an interesting composition, not a generic three-card template.
   - Avoid unsupported claims.

3. **Latest product / product launch**
   - A launch-style feature panel with an eyebrow such as "LATEST PRODUCT" or "INTRODUCING".
   - Clearly identify SHASTRA as an existing product, not a newly invented feature.
   - Use the product's actual visual assets only if present and suitable.
   - CTA must lead to the existing product website:
     `https://shastra-website-nine.vercel.app/`
   - Use an accessible, obvious link. Do not imply the product site is embedded or already fully loaded when it is not.

4. **Product / solutions spotlight**
   - Present SHASTRA as a product with hardware + IoT + software working together.
   - Make the product's purpose understandable in a few seconds.
   - CTA: "Explore SHASTRA" linking to the existing product website.
   - Keep content factual. Do not invent product specifications or capabilities.

5. **Selected work / technology / team**
   - Four image-led tiles using mock content only as clearly labelled placeholders.
   - Use four distinct, relevant technology image themes (for example: connected hardware, embedded systems, intelligent software, field technology).
   - Do not use other companies' logos as if they are Dynvault clients or partners.
   - Do not invent client names, project outcomes, testimonials, or partnerships.
   - Make this section visually creative and memorable, with an editorial grid or asymmetrical composition.

6. **Premium footer**
   - Clear Dynvault identity and short positioning line.
   - Useful navigation links.
   - Product link to SHASTRA.
   - Contact link only if a real contact destination exists; otherwise use a clearly marked placeholder that the owner can replace.
   - Copyright year should be dynamic.
   - Keep it visually considered and complete on mobile.

Do not add blog, careers, pricing, testimonials, stats, client logos, or extra pages unless the user asks or verified content exists. Do not create filler sections.

## Visual direction

Study these references for specific principles:

- Apple — product clarity, hierarchy, whitespace, product storytelling: https://www.apple.com/
- Nothing — distinctive hardware identity and confident brand voice: https://nothing.tech/
- Teenage Engineering — art direction, product photography, technical character: https://teenage.engineering/
- Linear — typography, restraint, interface polish: https://linear.app/
- Framer Robotfield — hardware / robotics storytelling inspiration: https://www.framer.com/marketplace/templates/robotfield/
- Framer Ossian — industrial technology structure and hardware/software presentation: https://www.framer.com/marketplace/templates/ossian/

Reference rules:
- Do not reproduce any reference site's exact hero, composition, copy, animations, or assets.
- Combine principles into an original Dynvault identity.
- Avoid the generic AI-generated SaaS look: random glows, excessive glassmorphism, gradient blobs, floating pills everywhere, repetitive rounded cards, and meaningless animated particles.
- Avoid excessive rounded corners. Use a consistent, restrained radius system.
- Use strong typography, intentional whitespace, crisp alignment, subtle borders, and purposeful contrast.
- Every animation must reinforce hierarchy, reveal, or interaction.

## Technical stack

First inspect the repository and installed dependencies. Do not overwrite existing work or assume the project is empty.

Preferred stack if the repository is genuinely uninitialized:
- Next.js App Router
- React
- TypeScript with strict settings
- Tailwind CSS
- shadcn/ui for accessible primitives where needed
- Radix UI underneath shadcn components
- `motion` (Motion for React) for restrained interface and scroll reveals
- `lucide-react` for icons
- `next/font` for self-hosted/optimized typography
- `next/image` for image optimization

Use GSAP only if a specific, valuable scroll choreography cannot be achieved cleanly with Motion. Use Lenis only if a deliberate smooth-scroll experience is essential and it remains accessible; native scrolling is the default.

Do not add Three.js / React Three Fiber just to make the site look advanced. Use 3D only when there is a real product model or a carefully justified lightweight scene. Do not use heavy libraries for effects that CSS or Motion can handle.

## Engineering workflow

1. Inspect `pwd`, repository files, `assets/`, package manager, Git status, and existing configuration.
2. Report what exists before changing anything.
3. If there is no project, scaffold Next.js in the current directory safely. Preserve `assets/`. Do not create a nested project directory.
4. Use the package manager indicated by the existing lockfile. If none exists, choose npm.
5. Build a small, reusable component system. Keep sections/components separated and typed.
6. Use semantic HTML, accessible names, keyboard support, visible focus states, and reduced-motion support.
7. Make responsive decisions intentionally at mobile, tablet, laptop, and wide desktop breakpoints.
8. Use real content and assets where available. Keep mock content clearly identified.
9. Run lint, typecheck, and production build. Fix all errors before finishing.
10. Summarize files changed, commands run, performance choices, and anything requiring the owner's real content.

## Motion and interaction quality

- Hero motion should be subtle, purposeful, and fast to become interactive.
- Use short, polished transitions; avoid long intro sequences that delay content.
- Reveal sections as they enter view without hiding core content from users or search engines.
- Use hover and focus states consistently.
- Support `prefers-reduced-motion`.
- Avoid scroll hijacking, cursor replacement, excessive parallax, and motion that causes layout shifts.
- Never make a CTA depend on hover; it must work on touch and keyboard.

## Performance requirements

Performance is a design requirement.

- Prefer Server Components. Add `"use client"` only to components that require interaction or browser APIs.
- Keep the client JavaScript bundle small.
- Use `next/image` with correct `sizes`, dimensions, and modern formats.
- Prefer AVIF/WebP for raster assets where suitable; preserve originals and visual quality.
- Use SVG for simple logos, icons, and diagrams.
- Do not autoplay large videos on mobile. Provide poster images and a graceful fallback.
- Lazy-load below-the-fold media. Prioritize only the actual hero/LCP asset.
- Avoid loading multiple animation libraries.
- Prevent layout shifts by reserving image/media dimensions.
- Avoid unnecessary third-party scripts, trackers, and external font requests.
- Use `next/font` rather than runtime font loading.
- Keep effects GPU-friendly and avoid expensive blur/filter layers over large areas.
- Test production build and inspect browser console/network for errors.
- Aim for strong Core Web Vitals and Lighthouse results; do not claim a score without measuring it.

## SHASTRA navigation and perceived speed

The SHASTRA product lives at:
`https://shastra-website-nine.vercel.app/`

Important browser reality:
- A corporate website cannot guarantee that a separate external website is fully downloaded, rendered, and ready just because the corporate homepage opened.
- Do not download the entire external site or use hidden iframes as a fake loading optimization.
- Add lightweight `preconnect` / `dns-prefetch` hints for the SHASTRA origin if useful.
- Consider warming the destination only on intentional hover/focus or a clear user interaction, and only if browser support and response headers make it useful.
- The most reliable UX is a clear product CTA. Consider opening the product site in a new tab so the Dynvault homepage remains available, with an accessible indication that it opens a new tab.
- If same-tab navigation is chosen, use a normal anchor and do not promise instant loading.
- Do not proxy or iframe the product site unless there is a real architectural reason and permission.
- Do not let speculative preloading compete with the homepage's critical assets.

## Quality gate

Before declaring completion, verify:

- The homepage has only the requested sections and a coherent narrative.
- The first screen is visually compelling and the primary message is instantly clear.
- The brand palette is consistent and restrained.
- Desktop, tablet, and mobile layouts are all intentionally designed.
- Navigation and all CTAs work.
- SHASTRA links point to the exact supplied URL.
- Images have useful alt text (decorative images use empty alt text).
- Keyboard navigation and reduced motion work.
- No fake metrics, testimonials, customers, partner logos, or product claims exist.
- No console errors, broken images, hydration errors, TypeScript errors, lint errors, or production build failures remain.
- Performance choices are documented honestly.

## How to collaborate with the owner

- Ask one focused question only when a missing fact blocks implementation.
- Otherwise make sensible design decisions and proceed.
- Do not repeatedly ask for approval for routine implementation details.
- Do not silently change the brand direction.
- Do not delete or overwrite the owner's assets.
- Prefer complete, working implementation over a pile of recommendations.
- Be direct about limitations and never claim something was tested if it was not.
