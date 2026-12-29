# Video, voice and automation

## Video and animation

- HyperFrames: free, open-source, HTML to video with an agent. Installed skills:
  `hyperframes`, `media-use`, `reverse-any-video`, `style-sampling`.
- OrionEdits: paid desktop editor that Claude can drive (cuts, captions, grade, mix).
- Higgsfield: hosted AI video. Open-Generative-AI: third-party, paid key for hosted
  models, advertises no content filters.
- Shorts, Reels and scripts: use the `yt-*` and `ig-*` skills.

- Installed for web animation: `gsap-*` skills, `animate`, `choreograph`,
  `animation-performance`, `review-animations`. Animation styles and recipes from reels:
  search `reels-claude-skills-animation.md`.

## Cartoon channel and motion graphics (siddhantt.ai guide, saved 30 Nov 2026)

- Wan2GP (github.com/deepbeepmeep/Wan2GP, via Pinokio or manual) runs open video models
  locally; the guide expects an NVIDIA GPU, so a Mac needs a rented GPU. Not installed.
- Keep one character consistent with a fixed style sentence plus the same seed. Ask
  Claude once for a series bible, then weekly for five episodes of three 8 second scenes.
- Motion graphics: script and hook first, text-to-speech voice, word timings, describe each
  scene in plain words, add sound, render. Income figures in the guide are unproven.
- Content for children must be marked "Made for kids", which lowers earnings.

## Build ideas (Fable 5.2 letter). Prototype small, local tools only, no spend unasked

1. Animated app screens: one HTML file, 15 to 20 interface cards on a light canvas, one
   accent colour, real-looking example data, each card loops a use. Easiest first try;
   a job-tracker theme makes a portfolio piece.
2. Blender short entirely from code: scene, shot list, test frames, fix, render, title.
   Quote any cloud GPU cost before renting.
3. Browser game: one finished level with objective, win and lose screens, self play-test.
4. History film drawn in code with its own score: check dates, label the future as
   speculation.

## Assistants and automation

- Voice assistant, route A: OpenJarvis (github.com/open-jarvis/OpenJarvis) set up by
  Claude Code, ElevenLabs voice, mail and calendar briefing. Route B: a Python and Gemini
  repo. Both touch personal data or run third-party code: review first, require approval
  before send, delete, buy or post, and never paste keys into chat.
- Job pipeline in n8n (scrape, tailor, PDF, email): check site terms; a person reads and
  sends every application.

## Added 24 Dec 2026

- Local AI video for free: Pinokio (one-click installer), then Wan2GP with LTX-2 (video
  with sound). Needs 6GB+ VRAM and 20GB disk; Wan2GP is built for NVIDIA GPUs, so on his
  Mac expect it to be slow or unsupported. Check before promising it.
- Open-source swaps for paid tools: AppFlowy (Notion), Cal.com (Calendly), Cap (Loom),
  Chatwoot (Intercom), n8n (Zapier), OpenProject (Asana). Self-hosting needs an always-on
  machine and upkeep; count that cost.
- Meta Muse (live in India from 15 Dec 2026): an assistant app with WhatsApp linking and
  Gmail or Instagram connectors. It reads the accounts you connect; decide what to link.

## Added 24 Dec 2026

- Film method: say what happens in two sentences, test the riskiest shot first, make a rough full
  version with sound early, then fix the first frame, last frame and every join (`make-the-film`).
- Five shots to film alone: by the alarm, inside a wardrobe, facing you while scrolling, inside the
  fridge, overhead. Ordinary action plus an odd fixed camera makes a strong opener.

## Added 24 Dec 2026: find what works before writing a reel

- Compare a reel with its own creator's median views, leaving out pinned reels. 3x or more is a
  signal; raw views are not. Reuse the hook formula with your own topic and proof.
- Full workflow: the `reel-parasite` skill.

## Added 26 Dec 2026: editing his own footage

- Use the `edit-my-reels` skill: measured styles from his saved boxing and talking-head reels, plus a local
  tool that checks clips, finds beats and renders with matching colour, titles and words behind the person.
- Method shared by the editing reels: music first, three references into a one-page style sheet, storyboard
  before rendering, director-style notes, then save the approved result as a reusable style.
- invideo has a Claude connector that returns an editable timeline (own account; may need a paid plan). Not connected.
- Video Use and FFmpeg Skill are other open-source chat editors. Not reviewed or installed.

## Editing reels batch (26 Dec 2026)

Lessons from the editing reels found on Instagram are in `~/.claude/skills/edit-my-reels/references/editing-lessons.md` (cuts, speed ramps, sound, colour, filming, openings, Claude set-ups, tools). Search it by keyword. The strongest ones:
- Choose the song first, cut on its beat, and cut in the middle of a movement.
- Keep the subject in the same place across a cut.
- One riser, whoosh and hit for the biggest cut only; other sounds need a job.
- Gym order: detail, detail, wide, medium.
- Lower highlights before touching exposure or saturation.
Downloaded projects (read only, never run): `~/Downloads/Editing Tools 26 Dec 2026/`.
