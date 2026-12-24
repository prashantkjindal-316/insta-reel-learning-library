# Web design

## Why pages look AI-made

Swap the company name and nothing changes: a huge "transform your X" headline, a glowing
button, rows of identical cards that say little about the product.

## Brief first (ask in one batch, then wait for approval)

Business, offer in plain words, ideal customer, ONE primary action, where visitors come
from, three personality adjectives, real assets and proof, reference sites and what
exactly he likes in them. "Make it premium" cannot be checked; "keep the opening this
simple, product screenshot beside the headline" can.

Never invent testimonials, clients, numbers, prices or guarantees. Drop sections that
have no real proof.

Propose before building: audience and goal in one line, section order, hero headline,
subhead and button, three to five outcome benefits, three-step "how it works", FAQs from
confirmed facts. If the headline could fit five unrelated businesses, rewrite it.

## Build and refine

- Define tokens once and reuse them; do not invent new values mid-build.
- Refine one section at a time and say what changed and why.
- Name five concrete weaknesses (hierarchy, type, spacing, repetition, button, mobile,
  real content) instead of "make it better".
- Remove gradients or cards that only fill space.
- Keep a short record of approved fonts, colours, buttons and rejected ideas.

## Launch check (report PASS, NEEDS FIX or NOT TESTED with evidence)

390 px overflow, a real phone and desktop, hero readability, every link, real form
submission arriving, validation, hover, focus, loading, empty and error states, reduced
motion, alt text, title and description, favicon and share image, legal links, no
placeholder content.

SEO basics: sitemap.xml, robots.txt, canonical, meta description, Open Graph, Twitter
card, JSON-LD, web manifest, lang attribute, semantic HTML.

## Live 3D, scroll-driven (three.js + Next.js)

Use when there is a physical object worth showing (lens, headphones, bottle, synth).

1. One object, one physical action (hold to power, twist, open, pull apart, tilt).
2. List parts with real millimetre sizes. Five scroll beats: hero, close-up, apart,
   around, back together.
3. One fixed full-screen canvas under normal HTML sections. Wrapper uses
   `overflow-x: clip`; `hidden` breaks sticky sections.
4. Geometry in code: 2D shapes merged, traced, extruded, tiny polished bevel (0.05 mm).
5. `MeshPhysicalMaterial`; metal: metalness 1, roughness about 0.3, anisotropy for
   brushed faces. Two finishes per part: satin face, polished edge.
6. Studio environment via PMREM: dark room, one off-axis softbox, two strip lights,
   cursor rotates it. Glass reflects the environment only.
7. Camera driven by a scroll cue list; frame by object size so phones and monitors match.
8. Staggered exploded view, labels in two columns, optional wireframe toggle.
9. One clock drives all motion; slow motion scales time. Synthesise sound with Web Audio,
   unlocked by a user gesture.
10. Light post chain (MSAA, HDR, high-threshold bloom, ACES, grain). Cap pixel ratio
    near 1.75 on phones, lower quality under 40 fps, compile shaders behind the loader.

Traps: lathe profiles drawn the wrong way render inside out; drive text reveals from
scroll position, not observers; headless browsers render 3D at about 1 fps, so judge
motion on a real device.

## Motion (installed 30 Nov 2026)

Use `gsap-core` and `gsap-scrolltrigger` (plus `gsap-react` in React) for GSAP work,
`animate` and `choreograph` for interface motion, `review-animations` and
`animation-performance` before calling it done. Reel ideas on effects, libraries and
inspiration sites: search `reels-claude-skills-animation.md` and `reels-other-tech.md`.

## Fast, lively dashboard over a photo background (1 Dec 2026, built on Friday and Jarvis)

Sources: instagram.com/p/DgWz7i7TRuV (admin dashboard: frosted panels over a photo, slim
icon dock with tooltips and active pill, gauges, stat cards, toggles, table with a detail
panel, small hover lift), /DgV6rFJt7b9 (particle sphere that changes colour with state),
/DfUaNIMSKca (orb styles: Ribbon, Shards, Circuit, Membrane, Lattice, Fluid, Aura, Swarm,
Companion). Rebuilt in plain JS and CSS; nothing from the posts was installed.

- Lag came from several full-screen canvas loops plus blend modes and filters. Keep the
  wallpaper still, allow one animated canvas (about 24 fps, stopped when hidden or off
  screen), move everything else with CSS transform and opacity, no backdrop-filter.
- Orbs he settled on: Swarm particle sphere for Jarvis, a red Cortex wire orb for Friday
  (the earlier Aura glass orb was replaced).
- Overview he accepted the direction of: a bento grid with the orb as hero, goal gauge,
  stat cards, news with pictures, jobs with a detail panel. A plain row of cards was
  rejected. A daily chart line is drawn only when the data really carries that date.
- Background and click effect: he rejected bubbles, then a water drop. What he asked for is
  his portfolio's own effect (www.prashantkjindal.com, source in portfolio/index.html):
  one WebGL canvas of drifting dots, threads to the pointer, a ring that spreads from a
  click and pushes the dots. When he names his portfolio, copy that code and its numbers.
- Pop sounds: synthesise with Web Audio after a user gesture, give a visible Sound toggle
  (remembered), stay silent while the microphone is listening.
- Dock: icons at 68px, opening on hover or keyboard focus (`:has(a:focus-visible)`, so a
  mouse click does not leave it open); horizontal strip on phones. The open menu must push
  the page (animate the grid column), never cover it.
- Hover lift on tiles only, never on tables. Respect reduced motion.
- After editing, bump `?v=` and hard reload: a static server can serve a cached index.html.
- A hidden browser pane throttles animation, so frame rate cannot be measured there; say so.

## Resources he saved (check licence and price before use)

- elayadesign/ai-design-skills (MIT): `landing-page-design` SKILL.md. Ask before installing.
- GetLayers (paid): cinematic site, 3D scene, gradient and section prompts; its Next.js
  starter ships agent rules, QA, performance and SEO skills.
- threeui.com (3D components), Lumette kits (paid), liquidGL (Apple-style glass effect).
- EZYE "5 React libraries" page: names are behind an email form and were NOT retrieved.
- For a fuller design system across web, social and newsletter, start from tokens, not
  from one page.

## Prototype that shows product thinking

One feature the target company lacks, two screens with working navigation, realistic mock
data labelled as such, a named design direction (palette plus two reference products),
React, Tailwind and Recharts.

## Added 24 Dec 2026

- Name the stack up front instead of letting the AI choose (ai.with.etqad reel). For an
  Indian business site: Next.js, Tailwind and shadcn/ui; Supabase (database, auth,
  storage) or Firebase; Razorpay or Cashfree for payments; Cloudflare Pages or Vercel.
  A plain static site (like Stop the scroll on GitHub Pages) needs none of this; match the
  stack to what the site must do.
- prompt-motion.com: gallery of AI-made motion pieces, each with the prompt or skill behind
  it. Use it as a reference board before writing an animation prompt.
- To copy an animation you admire, the `reanimate` skill (see claude-tooling.md) measures
  the original and the copy frame by frame instead of guessing. Ask before installing.

## Added 24 Dec 2026

- Before any open creative choice, write down the first idea, then move away from it on purpose
  using a real detail of the client, place or person (`antialgorithm`).
- One scroll moment per page, described in one sentence, then checked with screenshots at points all
  the way down on desktop and phone (Scrolltide method, in the skill library).
