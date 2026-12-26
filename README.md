# Design skills

138 agent skills for UI design, motion, visual styles, reports, illustration and WebGL, sorted into 9 topics. Each skill is a folder with a `SKILL.md` (frontmatter + instructions) plus optional `references/`, `scripts/`, `templates/` and demos.

They follow the open [Agent Skills](https://agentskills.io) format, so they work with Claude Code, Codex, Cursor and [Hermes Agent](https://github.com/NousResearch/hermes-agent).

## Install

Copy the skills you want into your agent's skills directory:

```bash
git clone https://github.com/asispan/design-skills
cp -r design-skills/07-motion/animate ~/.claude/skills/        # Claude Code
cp -r design-skills/07-motion/animate ~/.hermes/skills/        # Hermes Agent
```

Some skills cross-reference each other by name, and several mention Hermes-specific paths (`~/.hermes/...`). Adjust those paths for other agents.

## Topics

- [Process, taste and review (28)](#process-taste-and-review-28)
- [Page types (7)](#page-types-7)
- [Reports and data visuals (5)](#reports-and-data-visuals-5)
- [Visual styles and design systems (26)](#visual-styles-and-design-systems-26)
- [CSS details and small components (16)](#css-details-and-small-components-16)
- [Illustration (6)](#illustration-6)
- [Motion (26)](#motion-26)
- [Backgrounds, WebGL and cursor effects (21)](#backgrounds-webgl-and-cursor-effects-21)
- [Images (3)](#images-3)

## Process, taste and review (28)

| Skill | What it does | Source |
|---|---|---|
| [`apple-design`](01-process-taste-review/apple-design/SKILL.md) | Apple's approach to interface design and fluid, physical motion, translated for the web | [emilkowalski/skills](https://github.com/emilkowalski/skills) |
| [`ask-emil`](01-process-taste-review/ask-emil/SKILL.md) | Ask which skill or flow fits your situation | [emilkowalski/skills](https://github.com/emilkowalski/skills) |
| [`audit-ai-design-slop`](01-process-taste-review/audit-ai-design-slop/SKILL.md) | Audit websites, apps, screenshots, mockups, and design code for harmful AI-design clichés, generic generated defaults, and established UI de… | [MengTo/Skills](https://github.com/MengTo/Skills) |
| [`audit-reference-originality`](01-process-taste-review/audit-reference-originality/SKILL.md) | Audit a website or digital experience against its supplied source references for originality and plagiarism risk | [MengTo/Skills](https://github.com/MengTo/Skills) |
| [`break-ui`](01-process-taste-review/break-ui/SKILL.md) | Try to break a piece of UI by feeding it worst-case data — long names, unbreakable emails, one-letter names, missing fields, huge counts, ze… | [emilkowalski/skills](https://github.com/emilkowalski/skills) |
| [`build-awwwards-quality-sites`](01-process-taste-review/build-awwwards-quality-sites/SKILL.md) | Art-direct and implement distinctive, motion-rich marketing, editorial, portfolio, and landing websites with original reference-inspired ima… | [MengTo/Skills](https://github.com/MengTo/Skills) |
| [`build-daily-inspiration-sites`](01-process-taste-review/build-daily-inspiration-sites/SKILL.md) | Turn a completed daily UI inspiration capture into exactly five original landing-page builds, one per separate Codex task, using Sites | [MengTo/Skills](https://github.com/MengTo/Skills) |
| [`claude-design`](01-process-taste-review/claude-design/SKILL.md) | Use when designing HTML pages, decks, or IG story images | [NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent) |
| [`daily-ui-inspiration-capture`](01-process-taste-review/daily-ui-inspiration-capture/SKILL.md) | Create a recurring daily UI inspiration capture | [MengTo/Skills](https://github.com/MengTo/Skills) |
| [`design-first-ui-prompting`](01-process-taste-review/design-first-ui-prompting/SKILL.md) | Use when you need design-first, spec-driven, skimmable prompts for UI generation | [MengTo/Skills](https://github.com/MengTo/Skills) |
| [`design-md`](01-process-taste-review/design-md/SKILL.md) | Author/validate/export Google's DESIGN.md token spec files | [NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent) |
| [`design-reference-bank`](01-process-taste-review/design-reference-bank/SKILL.md) | Ground UI design in 287 real-site guides via dbank.py | Original |
| [`emil-design-eng`](01-process-taste-review/emil-design-eng/SKILL.md) | Emil Kowalski's design-engineering philosophy for UI polish, component design, animation decisions, and the invisible details that make soft… | [emilkowalski/skills](https://github.com/emilkowalski/skills) |
| [`figma-mcp-direct`](01-process-taste-review/figma-mcp-direct/SKILL.md) | Use for Figma MCP work: edits, assets, comment reviews | Original |
| [`generate-reference-inspired-brand-worlds`](01-process-taste-review/generate-reference-inspired-brand-worlds/SKILL.md) | Generate multiple original brand campaign worlds from a supplied visual reference while controlling how close the new work feels without cop… | [MengTo/Skills](https://github.com/MengTo/Skills) |
| [`html-to-interaction-prompts`](01-process-taste-review/html-to-interaction-prompts/SKILL.md) | Convert a supplied HTML page or generated HTML reference into a screenshot-backed article containing multiple reusable interaction prompts | [MengTo/Skills](https://github.com/MengTo/Skills) |
| [`impeccable`](01-process-taste-review/impeccable/SKILL.md) | Use when the user wants to design, redesign, shape, critique, audit, polish, simplify, harden, animate, or otherwise improve a frontend inte… | [pbakaus/impeccable](https://github.com/pbakaus/impeccable) |
| [`json-render-ui-answers`](01-process-taste-review/json-render-ui-answers/SKILL.md) | Answer with json-render UI components, not prose | Original |
| [`learn-taste`](01-process-taste-review/learn-taste/SKILL.md) | Turn a session's design corrections into rules, with their why, in DESIGN.md, a project skill, or a lint check | [emilkowalski/skills](https://github.com/emilkowalski/skills) |
| [`mobile-native`](01-process-taste-review/mobile-native/SKILL.md) | Make a web app feel native on a phone — the small CSS and meta-tag fixes that separate "a website in a browser" from something that feels in… | [emilkowalski/skills](https://github.com/emilkowalski/skills) |
| [`no-ai-design-slop`](01-process-taste-review/no-ai-design-slop/SKILL.md) | Prevent and remove generic AI-generated design defaults, incoherent visual choices, and established UI defects while creating, revising, or … | [MengTo/Skills](https://github.com/MengTo/Skills) |
| [`pick-ui-library`](01-process-taste-review/pick-ui-library/SKILL.md) | Pick the library for a frontend task from a curated list — primitives, toasts, drawers, command menus, OTP, numbers, charts, virtualization,… | [emilkowalski/skills](https://github.com/emilkowalski/skills) |
| [`prototype`](01-process-taste-review/prototype/SKILL.md) | Build multiple genuinely different versions of a UI piece you describe, rendered behind a visual picker so you can flip through them live an… | [emilkowalski/skills](https://github.com/emilkowalski/skills) |
| [`stageshow`](01-process-taste-review/stageshow/SKILL.md) | Build faux product UI that looks like a real product, as a still illustration or an animated demo with a cursor | Benji Taylor (Stageshow) |
| [`stitched-full-page-capture`](01-process-taste-review/stitched-full-page-capture/SKILL.md) | Capture or repair reliable full-page screenshots for lazy-loaded, scroll-animated, Framer, WebGL/canvas, or reveal-heavy web pages | [MengTo/Skills](https://github.com/MengTo/Skills) |
| [`tailwindcss`](01-process-taste-review/tailwindcss/SKILL.md) | Use when designing/implementing UI with Tailwind CSS (layout, typography, responsive, theming, component patterns) | [MengTo/Skills](https://github.com/MengTo/Skills) |
| [`ux-design-skill`](01-process-taste-review/ux-design-skill/SKILL.md) | Studio-grade UX/UI design process with Koto-level craft, plus ten measurable [layout rules](01-process-taste-review/ux-design-skill/references/layout-math.md) with tested helpers and [page anatomy and gates](01-process-taste-review/ux-design-skill/references/page-anatomy-gates.md) | Original; page gates adapted from [Nutlope/hallmark](https://github.com/Nutlope/hallmark) (MIT) |
| [`video-to-superprompt`](01-process-taste-review/video-to-superprompt/SKILL.md) | Turn a reference video into a super detailed recreation or inspiration prompt | [MengTo/Skills](https://github.com/MengTo/Skills) |

## Page types (7)

| Skill | What it does | Source |
|---|---|---|
| [`documentary-brutalist-agency`](02-page-types/documentary-brutalist-agency/SKILL.md) | Create or redesign creative agency, production studio, architecture, culture, and portfolio websites with billboard typography, hard black-a… | [MengTo/Skills](https://github.com/MengTo/Skills) |
| [`editorial-portfolio-chapters`](02-page-types/editorial-portfolio-chapters/SKILL.md) | Create or redesign creative-studio, agency, photographer, artist, and portfolio websites where project work leads the story | [MengTo/Skills](https://github.com/MengTo/Skills) |
| [`editorial-service-booking`](02-page-types/editorial-service-booking/SKILL.md) | Create or redesign appointment-based service websites for salons, barbers, spas, wellness studios, clinics, and hospitality brands | [MengTo/Skills](https://github.com/MengTo/Skills) |
| [`landing-page`](02-page-types/landing-page/SKILL.md) | Use when designing or rewriting a high-converting landing page (single-offer page) for SaaS/apps/services | [MengTo/Skills](https://github.com/MengTo/Skills) |
| [`operational-enterprise-ai`](02-page-types/operational-enterprise-ai/SKILL.md) | Create or redesign enterprise AI, automation, security, and operations product pages that explain system boundaries, approvals, auditability… | [MengTo/Skills](https://github.com/MengTo/Skills) |
| [`pricing-page`](02-page-types/pricing-page/SKILL.md) | Use when designing or rewriting a high-converting SaaS pricing page (structure, plan design, copywriting, SEO/AEO, FAQs, layout patterns, ex… | [MengTo/Skills](https://github.com/MengTo/Skills) |
| [`product-proof-saas`](02-page-types/product-proof-saas/SKILL.md) | Create or redesign SaaS and AI product landing pages where a real workflow, interface, or deterministic demo is the central proof | [MengTo/Skills](https://github.com/MengTo/Skills) |

## Reports and data visuals (5)

| Skill | What it does | Source |
|---|---|---|
| [`architecture-diagram`](03-reports-data-visuals/architecture-diagram/SKILL.md) | Dark-themed SVG architecture/cloud/infra diagrams as HTML | Cocoon AI via NousResearch/hermes-agent |
| [`data-craft`](03-reports-data-visuals/data-craft/SKILL.md) | Use when building a web-first data briefing, tearsheet or dashboard HTML | data-craft contributors |
| [`editorial-report-design`](03-reports-data-visuals/editorial-report-design/SKILL.md) | Use when an HTML/PDF report must look well designed | Original |
| [`lieflat-charts`](03-reports-data-visuals/lieflat-charts/SKILL.md) | Template-driven charts and reports: builds HTML charts from the Lupi, Basics, Glance, Maps and Interactive galleries, plus publishable HTML reports from 12 full-page templates (English/Chinese); Mono theme as fallback | [larashero3-dotcom/lieflat-charts](https://github.com/larashero3-dotcom/lieflat-charts) |
| [`pdf-report-generation`](03-reports-data-visuals/pdf-report-generation/SKILL.md) | Build print-quality PDF reports via HTML + headless Chrome | Original |

## Visual styles and design systems (26)

| Skill | What it does | Source |
|---|---|---|
| [`agency-grid-layout-minimal`](04-visual-styles/agency-grid-layout-minimal/SKILL.md) | Create a minimal agency design system with a disciplined editorial grid, oversized typography, quiet uppercase utility labels, restrained im… | [MengTo/Skills](https://github.com/MengTo/Skills) |
| [`blue-cloudy-clean-modern`](04-visual-styles/blue-cloudy-clean-modern/SKILL.md) | Create a clean modern design system with a luminous blue sky atmosphere, soft drifting cloud light, minimal white framing, and serene premiu… | [MengTo/Skills](https://github.com/MengTo/Skills) |
| [`blue-laser-clean-glass-layout`](04-visual-styles/blue-laser-clean-glass-layout/SKILL.md) | Create a clean dark glass layout system with a thin blue laser atmosphere, frosted premium shells, and polished dashboard structure | [MengTo/Skills](https://github.com/MengTo/Skills) |
| [`book-serif-index`](04-visual-styles/book-serif-index/SKILL.md) | Create an archival book-reader design system with serif-led pages, mono index navigation, aged paper surfaces, margin notes, and a premium c… | [MengTo/Skills](https://github.com/MengTo/Skills) |
| [`bright-green-tech-system-webgl`](04-visual-styles/bright-green-tech-system-webgl/SKILL.md) | Create a bright-green technical design system with structured split layouts, hard-framed dark surfaces, mono utility labels, and a prominent… | [MengTo/Skills](https://github.com/MengTo/Skills) |
| [`clean-minimal-beige-light-mode`](04-visual-styles/clean-minimal-beige-light-mode/SKILL.md) | Create a clean minimal beige light-mode design system with warm neutral shells, quiet process grids, restrained accent color, and elegant lo… | [MengTo/Skills](https://github.com/MengTo/Skills) |
| [`dark-blue-contrasting-clean`](04-visual-styles/dark-blue-contrasting-clean/SKILL.md) | Create a dark-blue clean design system with strong contrast, cobalt gradient feature blocks, crisp framed structure, and restrained premium … | [MengTo/Skills](https://github.com/MengTo/Skills) |
| [`dark-glass-clean-layout`](04-visual-styles/dark-glass-clean-layout/SKILL.md) | Create a dark glass layout system with frosted premium shells, clean multi-column workspace structure, floating data cards, and restrained a… | [MengTo/Skills](https://github.com/MengTo/Skills) |
| [`dither-laser-dark-mode`](04-visual-styles/dither-laser-dark-mode/SKILL.md) | Create a dark premium design system that combines near-black surfaces, subtle ordered-dither texture, and a thin accent-colored laser atmosp… | [MengTo/Skills](https://github.com/MengTo/Skills) |
| [`editorial-tech`](04-visual-styles/editorial-tech/SKILL.md) | Blend editorial magazine composition with precision product-tech detailing using asymmetrical grids, cinematic media bands, mono utility lab… | [MengTo/Skills](https://github.com/MengTo/Skills) |
| [`framed-grid-layout`](04-visual-styles/framed-grid-layout/SKILL.md) | Create minimal framed grid layouts with thin visible boundary lines, L-shaped corner brackets, subtle diagonal line texture, and strict sect… | [MengTo/Skills](https://github.com/MengTo/Skills) |
| [`framed-tech-dark-border-gradient`](04-visual-styles/framed-tech-dark-border-gradient/SKILL.md) | Create a framed dark technical design system with border-gradient shells, asymmetrical grid panels, mono utility labeling, and restrained mo… | [MengTo/Skills](https://github.com/MengTo/Skills) |
| [`funky-purple-container-tech`](04-visual-styles/funky-purple-container-tech/SKILL.md) | Create a dark container-led technical design system with fuchsia-purple accents, layered rounded shells, crisp frame lines, and playful futu… | [MengTo/Skills](https://github.com/MengTo/Skills) |
| [`glass-dark-mode-clock`](04-visual-styles/glass-dark-mode-clock/SKILL.md) | Create a dark glass design system with frosted shells, soft beam grids, circular clock-like calibration dials, and precise sci-fi instrument… | [MengTo/Skills](https://github.com/MengTo/Skills) |
| [`glass-dark-ui`](04-visual-styles/glass-dark-ui/SKILL.md) | Build dark-mode glassmorphism interfaces with readable contrast, frosted surfaces, and gradient borders using a pseudo-element mask | [MengTo/Skills](https://github.com/MengTo/Skills) |
| [`high-contrast-skeuomorphic-clean`](04-visual-styles/high-contrast-skeuomorphic-clean/SKILL.md) | Create a high-contrast clean skeuomorphic design system with molded dark surfaces, crisp light separation, tactile inset depth, and restrain… | [MengTo/Skills](https://github.com/MengTo/Skills) |
| [`image-first-grid-layout`](04-visual-styles/image-first-grid-layout/SKILL.md) | Create an image-led grid design system with full-bleed photography, structural guide lines, anchored content blocks, and restrained technica… | [MengTo/Skills](https://github.com/MengTo/Skills) |
| [`light-mode-paper-technical`](04-visual-styles/light-mode-paper-technical/SKILL.md) | Create a light-mode technical design system with warm paper surfaces, dark outer framing, subtle diagonal texture, precise bracketed geometr… | [MengTo/Skills](https://github.com/MengTo/Skills) |
| [`mesh-gradient-dark-blue-clean`](04-visual-styles/mesh-gradient-dark-blue-clean/SKILL.md) | Create a futuristic, premium, clean dark-blue mesh-gradient design system across background rendering, hero shell, navigation, floating node… | [MengTo/Skills](https://github.com/MengTo/Skills) |
| [`nested-container-clean-agency`](04-visual-styles/nested-container-clean-agency/SKILL.md) | Create a clean agency design system built from nested containers, with an outer editorial shell, inset dark feature blocks, rounded premium … | [MengTo/Skills](https://github.com/MengTo/Skills) |
| [`nested-container-frames`](04-visual-styles/nested-container-frames/SKILL.md) | Create a container-in-container layout system using nested frames | [MengTo/Skills](https://github.com/MengTo/Skills) |
| [`orange-clean-paper-saas`](04-visual-styles/orange-clean-paper-saas/SKILL.md) | Create a clean paper-toned SaaS design system with warm neutrals, orange accent signals, rounded premium forms, and polished product illustr… | [MengTo/Skills](https://github.com/MengTo/Skills) |
| [`skeuomorphic-ui`](04-visual-styles/skeuomorphic-ui/SKILL.md) | Create skeuomorphic web UI surfaces with layered gradients, stacked inner and outer shadows, reflective gradient borders, micro texture, and… | [MengTo/Skills](https://github.com/MengTo/Skills) |
| [`split-layout-technical`](04-visual-styles/split-layout-technical/SKILL.md) | Create a technical split-screen design system with dual panels, fine frame lines, mono metadata, quiet editorial typography, and premium ins… | [MengTo/Skills](https://github.com/MengTo/Skills) |
| [`tech-green-dark-mode-modern`](04-visual-styles/tech-green-dark-mode-modern/SKILL.md) | Create a modern dark-mode technical design system with matte-black surfaces, emerald signal accents, mono system labeling, framed dashboard … | [MengTo/Skills](https://github.com/MengTo/Skills) |
| [`technical-wireframe-info-layout`](04-visual-styles/technical-wireframe-info-layout/SKILL.md) | Create a monochrome technical wireframe design system with exploded 3D structure, connector annotations, sparse information labels, and prec… | [MengTo/Skills](https://github.com/MengTo/Skills) |

## CSS details and small components (16)

| Skill | What it does | Source |
|---|---|---|
| [`beam-glow-states`](05-css-details/beam-glow-states/SKILL.md) | Create React loading, processing, selected, current, focus, and pressed states with the border-beam package's animated edge glow | [MengTo/Skills](https://github.com/MengTo/Skills) |
| [`beautiful-shadows`](05-css-details/beautiful-shadows/SKILL.md) | Apply exact Tailwind arbitrary shadow utilities for polished, layered neutral elevation | [MengTo/Skills](https://github.com/MengTo/Skills) |
| [`company-logos`](05-css-details/company-logos/SKILL.md) | Use Iconify Simple Icons logos (64x64) instead of text logos | [MengTo/Skills](https://github.com/MengTo/Skills) |
| [`container-lines`](05-css-details/container-lines/SKILL.md) | Add vertical container-size guide lines with mini corner squares for precise, structured web layouts | [MengTo/Skills](https://github.com/MengTo/Skills) |
| [`corner-diagonals`](05-css-details/corner-diagonals/SKILL.md) | Apply diagonal-cut corners and chamfered edges to buttons, cards, panels, and container shells | [MengTo/Skills](https://github.com/MengTo/Skills) |
| [`corner-lasers`](05-css-details/corner-lasers/SKILL.md) | Create a corner-anchored laser composition with thin beams, a bright emitter node, bloom, and atmospheric glow or fog | [MengTo/Skills](https://github.com/MengTo/Skills) |
| [`css-alpha-masking`](05-css-details/css-alpha-masking/SKILL.md) | Apply CSS alpha masking with linear-gradient for horizontal or vertical edge fades (mask-image and -webkit-mask-image) | [MengTo/Skills](https://github.com/MengTo/Skills) |
| [`css-border-gradient`](05-css-details/css-border-gradient/SKILL.md) | Apply subtle gradient-border treatments for premium web surfaces | [MengTo/Skills](https://github.com/MengTo/Skills) |
| [`gooey-blob-system`](05-css-details/gooey-blob-system/SKILL.md) | Create a gooey blob system using SVG filters where multiple shapes merge into a single fluid form | [MengTo/Skills](https://github.com/MengTo/Skills) |
| [`liquid-metal-border`](05-css-details/liquid-metal-border/SKILL.md) | Add and tune animated liquid-metal WebGL borders with the React `metal-fx` package | [MengTo/Skills](https://github.com/MengTo/Skills) |
| [`marquee-loop`](05-css-details/marquee-loop/SKILL.md) | Apply seamless infinite marquee loops using duplicated items | [MengTo/Skills](https://github.com/MengTo/Skills) |
| [`number-details`](05-css-details/number-details/SKILL.md) | Add decorative 01, 02, 03 numeric detail markers | [MengTo/Skills](https://github.com/MengTo/Skills) |
| [`progressive-blur`](05-css-details/progressive-blur/SKILL.md) | Create a layered CSS progressive blur (top or bottom) using multiple backdrop-filter masks for depth and softness | [MengTo/Skills](https://github.com/MengTo/Skills) |
| [`reveal-hover-effect`](05-css-details/reveal-hover-effect/SKILL.md) | Build cursor-following spotlight reveals that expose a second aligned image through a soft radial mask | [MengTo/Skills](https://github.com/MengTo/Skills) |
| [`solar-duotone-bold`](05-css-details/solar-duotone-bold/SKILL.md) | Use Iconify Solar Duotone Bold icon style | [MengTo/Skills](https://github.com/MengTo/Skills) |
| [`thinking-orbs`](05-css-details/thinking-orbs/SKILL.md) | Add accessible animated AI loading and agent-status indicators with the React thinking-orbs library | [MengTo/Skills](https://github.com/MengTo/Skills) |

## Illustration (6)

| Skill | What it does | Source |
|---|---|---|
| [`illustration-framed-panel`](06-illustration/illustration-framed-panel/SKILL.md) | Draws original design-and-coding scenes as SVG cards (480x360) in a framed-panel cartoon style | [MengTo/Skills](https://github.com/MengTo/Skills) |
| [`illustration-grainy-gouache`](06-illustration/illustration-grainy-gouache/SKILL.md) | Draws original cosy animal scenes as hand-authored SVG cards (480x360) in a grainy gouache, risograph-like style | [MengTo/Skills](https://github.com/MengTo/Skills) |
| [`illustration-halftone-line`](06-illustration/illustration-halftone-line/SKILL.md) | Draws hand-authored SVG spot illustrations in a halftone line style for design and coding scenes | [MengTo/Skills](https://github.com/MengTo/Skills) |
| [`illustration-ink-sketch`](06-illustration/illustration-ink-sketch/SKILL.md) | Draws hand-inked cartoon critters and living objects as SVG cards (480x360), each acting out a coding or design idea | [MengTo/Skills](https://github.com/MengTo/Skills) |
| [`illustration-line-interior`](06-illustration/illustration-line-interior/SKILL.md) | Draws original hand-written SVG spot scenes in the Line interior style, wide airy rooms or terraces where slim, realistic people do design a… | [MengTo/Skills](https://github.com/MengTo/Skills) |
| [`illustration-one-line`](06-illustration/illustration-one-line/SKILL.md) | Draws original hand-written SVG spot illustrations in the One-line style, joyful action figures doing design and coding work | [MengTo/Skills](https://github.com/MengTo/Skills) |

## Motion (26)

| Skill | What it does | Source |
|---|---|---|
| [`animate`](07-motion/animate/SKILL.md) | Build an animation from scratch, making the decisions in the order that determines whether it feels right — should it animate at all, what p… | [emilkowalski/skills](https://github.com/emilkowalski/skills) |
| [`animate-expo`](07-motion/animate-expo/SKILL.md) | Build animations in React Native and Expo, making the decisions in the order that determines whether they feel right — should it animate, wh… | [emilkowalski/skills](https://github.com/emilkowalski/skills) |
| [`animation-on-scroll`](07-motion/animation-on-scroll/SKILL.md) | Create an on-scroll animation trigger using IntersectionObserver with Tailwind-friendly animation classes and keyframes | [MengTo/Skills](https://github.com/MengTo/Skills) |
| [`animation-performance`](07-motion/animation-performance/SKILL.md) | Keep web animations inside the frame budget — animate composite-only properties, keep motion off the main thread when the page is busy, and … | [emilkowalski/skills](https://github.com/emilkowalski/skills) |
| [`animation-systems`](07-motion/animation-systems/SKILL.md) | Use when designing or implementing product-grade web motion like Stripe, Linear, Apple, and Vercel | [MengTo/Skills](https://github.com/MengTo/Skills) |
| [`animation-vocabulary`](07-motion/animation-vocabulary/SKILL.md) | Reverse-lookup glossary that turns a vague description of a web animation or motion effect into its exact term ("the bouncy thing when a pop… | [emilkowalski/skills](https://github.com/emilkowalski/skills) |
| [`ask-sonner`](07-motion/ask-sonner/SKILL.md) | Guide to Sonner, the React toast library — install and wire up the Toaster, pick the right toast() call, promise and loading toasts, updatin… | [emilkowalski/skills](https://github.com/emilkowalski/skills) |
| [`choreograph`](07-motion/choreograph/SKILL.md) | Coordinate several elements that animate together — decide what moves, in what order, how much they overlap, and what stays still — so a gro… | [emilkowalski/skills](https://github.com/emilkowalski/skills) |
| [`cinematic-gsap-lenis-motion-system`](07-motion/cinematic-gsap-lenis-motion-system/SKILL.md) | Create premium cinematic web motion systems with GSAP, ScrollTrigger, and Lenis | [MengTo/Skills](https://github.com/MengTo/Skills) |
| [`cinematic-scroll-storytelling`](07-motion/cinematic-scroll-storytelling/SKILL.md) | Create cinematic scroll-driven landing pages with Lenis smooth scrolling, GSAP ScrollTrigger, scroll-linked progression, staggered text reve… | [MengTo/Skills](https://github.com/MengTo/Skills) |
| [`find-animation-opportunities`](07-motion/find-animation-opportunities/SKILL.md) | Search a codebase or UI for places that don't animate but should, and reject everything that shouldn't | [emilkowalski/skills](https://github.com/emilkowalski/skills) |
| [`gestures`](07-motion/gestures/SKILL.md) | Build drag, swipe, and sheet interactions that track the finger 1:1 and stay interruptible | [emilkowalski/skills](https://github.com/emilkowalski/skills) |
| [`gsap`](07-motion/gsap/SKILL.md) | Use when you need to add or debug professional web animations with GSAP (timelines, ScrollTrigger, stagger, transforms) in HTML/CSS/JS/React | [MengTo/Skills](https://github.com/MengTo/Skills) |
| [`gsap-scrolltrigger-storytelling`](07-motion/gsap-scrolltrigger-storytelling/SKILL.md) | Build cinematic sticky product storytelling with GSAP ScrollTrigger, progressive UI reveals, scroll-synced animation, smooth interpolation, … | [MengTo/Skills](https://github.com/MengTo/Skills) |
| [`horizontal-scroll-scenes`](07-motion/horizontal-scroll-scenes/SKILL.md) | Build scene-by-scene chapters that advance left to right on one fixed stage while the user scrolls vertically, with native scroll as the onl… | [MengTo/Skills](https://github.com/MengTo/Skills) |
| [`improve-animations`](07-motion/improve-animations/SKILL.md) | Survey a codebase's animation and motion code as a senior motion advisor, then produce a prioritized audit and self-contained implementation… | [emilkowalski/skills](https://github.com/emilkowalski/skills) |
| [`masked-reveal`](07-motion/masked-reveal/SKILL.md) | Create masked staggered word reveals on scroll with GSAP ScrollTrigger | [MengTo/Skills](https://github.com/MengTo/Skills) |
| [`optimize-web-animations`](07-motion/optimize-web-animations/SKILL.md) | Profile, audit, and optimize frontend page performance with emphasis on animation work, memory-leak risks, long-session slowdowns, CSS anima… | [MengTo/Skills](https://github.com/MengTo/Skills) |
| [`paper-cinder-transition`](07-motion/paper-cinder-transition/SKILL.md) | Change between pages, chapters or scenes with a paper-burn transition, a ragged ember line that sweeps across the frame, chars the old page … | [MengTo/Skills](https://github.com/MengTo/Skills) |
| [`remove-animations`](07-motion/remove-animations/SKILL.md) | Find the animations an interface doesn't need and remove them — motion on keyboard actions, high-frequency surfaces, functional data, and de… | [emilkowalski/skills](https://github.com/emilkowalski/skills) |
| [`review-animations`](07-motion/review-animations/SKILL.md) | Reviews animation and motion code against a high craft bar derived from Emil Kowalski's design engineering philosophy | [emilkowalski/skills](https://github.com/emilkowalski/skills) |
| [`scroll-progress-timeline`](07-motion/scroll-progress-timeline/SKILL.md) | Turn any ordered process into a data-driven vertical or horizontal scroll story with a base line, progress fill, active step states, respons… | [MengTo/Skills](https://github.com/MengTo/Skills) |
| [`scroll-scrubbed-visual-sequence`](07-motion/scroll-scrubbed-visual-sequence/SKILL.md) | Build reversible scroll-controlled visual transformations with a pinned or sticky stage, normalized progress, and video, image-sequence, can… | [MengTo/Skills](https://github.com/MengTo/Skills) |
| [`scroll-scrubbed-word-reveal`](07-motion/scroll-scrubbed-word-reveal/SKILL.md) | Reveal marked-up text word by word as scroll progress advances, while preserving semantic inline links, emphasis, responsive line wrapping, … | [MengTo/Skills](https://github.com/MengTo/Skills) |
| [`scroll-world-storytelling`](07-motion/scroll-world-storytelling/SKILL.md) | Turn an article, case study, brand narrative, product journey, or long-form story into a cinematic scroll-driven landing page using one of t… | [MengTo/Skills](https://github.com/MengTo/Skills) |
| [`staggered-word-reveal`](07-motion/staggered-word-reveal/SKILL.md) | Create subtle editorial word-by-word text reveal animations where each word fades and rises into place once it enters the viewport | [MengTo/Skills](https://github.com/MengTo/Skills) |

## Backgrounds, WebGL and cursor effects (21)

| Skill | What it does | Source |
|---|---|---|
| [`add-mouse-driven-orbit`](08-webgl-backgrounds/add-mouse-driven-orbit/SKILL.md) | Add restrained mouse-driven orbit and parallax depth to a Three.js hero by damping one pointer target and splitting it across camera transla… | [MengTo/Skills](https://github.com/MengTo/Skills) |
| [`add-shader-cursor-trail`](08-webgl-backgrounds/add-shader-cursor-trail/SKILL.md) | Add the Shaders WebGPU mouse effect used for the Tidal Commons hero: a white twinkling halftone cursor trail driven by ChromaFlow, masked th… | [MengTo/Skills](https://github.com/MengTo/Skills) |
| [`ambient-section-particles`](08-webgl-backgrounds/ambient-section-particles/SKILL.md) | Add a restrained particle atmosphere inside one section with configurable shapes, density, gravity, wind, sway, rotation, recycling or settl… | [MengTo/Skills](https://github.com/MengTo/Skills) |
| [`atmosphere-background`](08-webgl-backgrounds/atmosphere-background/SKILL.md) | Create a dark atmospheric background with drifting vertical light folds, screen-blended glow, and a concentrated luminous corner or lower-ed… | [MengTo/Skills](https://github.com/MengTo/Skills) |
| [`background-grid-webgl`](08-webgl-backgrounds/background-grid-webgl/SKILL.md) | Create a perspective WebGL background grid with fading lines, subtle particle haze, slow forward drift, and gentle camera parallax | [MengTo/Skills](https://github.com/MengTo/Skills) |
| [`build-interactive-particle-trail`](08-webgl-backgrounds/build-interactive-particle-trail/SKILL.md) | Build a cursor or touch particle interaction that emits by distance along the traveled segment into a recycled GPU point pool, with optional… | [MengTo/Skills](https://github.com/MengTo/Skills) |
| [`build-threejs-scroll-worlds`](08-webgl-backgrounds/build-threejs-scroll-worlds/SKILL.md) | Build rich, scroll-controlled real-time Three.js experiences as one persistent 3D world whose camera, lighting, atmosphere, materials, objec… | [MengTo/Skills](https://github.com/MengTo/Skills) |
| [`build-wireframe-scan-reveal`](08-webgl-backgrounds/build-wireframe-scan-reveal/SKILL.md) | Reveal Three.js geometry with an expanding world-space scan whose wire cage leads the solid surface, then burns away | [MengTo/Skills](https://github.com/MengTo/Skills) |
| [`cobejs`](08-webgl-backgrounds/cobejs/SKILL.md) | Use when adding a lightweight interactive globe with cobe (canvas setup, markers, interaction, performance, integration with React/Next.js) | [MengTo/Skills](https://github.com/MengTo/Skills) |
| [`dither-background`](08-webgl-backgrounds/dither-background/SKILL.md) | Create a dark monochrome procedural background with enlarged square pixels and visible Bayer-style ordered dithering | [MengTo/Skills](https://github.com/MengTo/Skills) |
| [`globe-gl`](08-webgl-backgrounds/globe-gl/SKILL.md) | Use when implementing globe.gl (Globe.GL) for 3D globe data visualization with WebGL/ThreeJS, including setup, data layers (points, arcs, po… | [MengTo/Skills](https://github.com/MengTo/Skills) |
| [`globe-particles`](08-webgl-backgrounds/globe-particles/SKILL.md) | Create a globe-like 3D particle visualization with a dense luminous spherical core and thinner orbital ring or flattened disc | [MengTo/Skills](https://github.com/MengTo/Skills) |
| [`matterjs`](08-webgl-backgrounds/matterjs/SKILL.md) | Use when implementing 2D physics interactions with Matter.js, including Engine/World setup, Render/Runner configuration, adding bodies and c… | [MengTo/Skills](https://github.com/MengTo/Skills) |
| [`pointer-trail-emitter`](08-webgl-backgrounds/pointer-trail-emitter/SKILL.md) | Build a cursor trail whose spacing stays constant at any hand speed, by emitting motes per unit of distance travelled rather than on a timer… | [MengTo/Skills](https://github.com/MengTo/Skills) |
| [`shaders-cursor-ripples`](08-webgl-backgrounds/shaders-cursor-ripples/SKILL.md) | Add cursor-following fluid WebGPU distortion over an existing image with the Shaders library's ImageTexture and CursorRipples components | [MengTo/Skills](https://github.com/MengTo/Skills) |
| [`threejs-landscape`](08-webgl-backgrounds/threejs-landscape/SKILL.md) | Build a live Three.js landscape that stays quiet behind a subject — a noise heightfield on a polar grid so resolution follows the lens, grou… | [MengTo/Skills](https://github.com/MengTo/Skills) |
| [`unicorn-studio`](08-webgl-backgrounds/unicorn-studio/SKILL.md) | Use when embedding and customizing Unicorn Studio interactive animations on the web (embed, responsive sizing, performance, layering with UI… | [MengTo/Skills](https://github.com/MengTo/Skills) |
| [`vantajs`](08-webgl-backgrounds/vantajs/SKILL.md) | Use when adding animated WebGL background effects with Vanta.js (setup, parameters, resizing, performance, integration in React/Next.js) | [MengTo/Skills](https://github.com/MengTo/Skills) |
| [`webgl-3d-object`](08-webgl-backgrounds/webgl-3d-object/SKILL.md) | Create a real 3D WebGL object with geometric mesh depth, physically based material, directional and ambient lighting, perspective camera, su… | [MengTo/Skills](https://github.com/MengTo/Skills) |
| [`webgl-landing-steering`](08-webgl-backgrounds/webgl-landing-steering/SKILL.md) | Use when creating or refining WebGL-heavy landing pages and you need to steer toward a specific visual outcome (premium, technical, playful,… | [MengTo/Skills](https://github.com/MengTo/Skills) |
| [`webgl-laser`](08-webgl-backgrounds/webgl-laser/SKILL.md) | Create a fixed full-screen WebGL laser background effect with a thin white-hot vertical core, restrained brand-colored halo, and soft smoky … | [MengTo/Skills](https://github.com/MengTo/Skills) |

## Images (3)

| Skill | What it does | Source |
|---|---|---|
| [`aura-asset-images`](09-images/aura-asset-images/SKILL.md) | Use when you need high-quality stock-style images from Aura Assets (aura.build/assets) similar to Unsplash for design mockups and marketing:… | [MengTo/Skills](https://github.com/MengTo/Skills) |
| [`codex-gpt-image-2-5-flare`](09-images/codex-gpt-image-2-5-flare/SKILL.md) | Generate or edit artwork with built-in Codex image gen, especially transparent PNG ornaments, game sprites, emblems, and UI graphics | [MengTo/Skills](https://github.com/MengTo/Skills) |
| [`unsplash-asset-images`](09-images/unsplash-asset-images/SKILL.md) | Use when you need to pick high-quality Unsplash images for product/design assets (avatars, headshots, portraits, large website backgrounds, … | [MengTo/Skills](https://github.com/MengTo/Skills) |

## Sources and licences

This is a curated collection. Most skills come from other authors and keep their original licences; some have local edits. See [LICENSE.md](LICENSE.md) and `licenses/`.

| Source | Licence |
|---|---|
| [MengTo/Skills](https://github.com/MengTo/Skills) | MIT |
| [emilkowalski/skills](https://github.com/emilkowalski/skills) | MIT |
| [pbakaus/impeccable](https://github.com/pbakaus/impeccable) | Apache-2.0 |
| [NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent) (bundled skills) | MIT |
| Stageshow by Benji Taylor | MIT |
| data-craft contributors | MIT |
| [lieflat-charts](https://github.com/larashero3-dotcom/lieflat-charts) | PolyForm Noncommercial 1.0.0 (**no commercial use**) |
| Original skills in this repo | MIT |

Not included: `craft-design-engineering` (upstream [gustavo-fior/craft](https://craft.gustavofior.com) has no licence; install it from there).

Known limitations: `design-reference-bank` queries a design corpus that is not bundled here, and `figma-mcp-direct` expects your own Figma MCP OAuth token.
