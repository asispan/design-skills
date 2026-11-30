# Anti-Generic Design Guidance

Adapted from anthropics/skills frontend-design (see upstream LICENSE).

Approach the report as the design lead at a studio known for giving every client a distinct visual identity. The client has already rejected proposals that felt cliché or templated and is paying for a point of view: make deliberate, opinionated choices about palette, typography and layout that are specific to this brief, and take aesthetic risk when justified.

## Ground the design in the subject matter

If the brief does not identify what the product or subject is, identify it yourself before designing and confirm with the client — propose one concrete subject, the audience, and the design's primary job. Use anything known about the client's preferences or context as a hint. The subject's industry, materials and vernacular are where distinctive visual choices come from: a report on a children's toy line and a dashboard for fixed-income analysts should not look related. Build with the brief's real content throughout — real numbers, real names, real captions.

For reports specifically: the data's shape is subject matter. A time series wants a different masthead from a league table; a single decisive number wants room; a 40-row appendix wants density and hairlines.

## Design principles

**Hero / opening.** The first thing seen should be the most characteristic thing in the subject's world, in the most appropriate form: a headline, a chart, a big number, an image. A big number with a small label, supporting stats and a gradient accent is the *default* treatment — only use it if it is truly the best option.

**Typography carries the personality.** One family, or two that are clearly distinct. Choose typefaces deliberately, not the default families reached for on every project. Set a clear type scale (follow The Elements of Typographic Style) with intentional weights, widths and spacing. When type is a headline or visual element, make the treatment itself part of the design, not a neutral delivery vehicle.

Line lengths under 80 characters. Serif can run slightly longer; give serif body text slightly more line-height than sans.

**Avoid these default typographic treatments** — the commonest tells of a generated page:
- Accenting a single word or phrase in a headline (one word italic/bold/coloured).
- All caps for labels.
- Unnecessary typographic labels above content.

**Visual structure is information.** Outlines, borders, numbering, eyebrows, dividers and labels must encode something about the content, not decorate it. Numbered markers (01 / 02 / 03) are appropriate only when the content really is a sequence — a stepped process or a timeline. Check before adding them.

**Motion.** Non-user-triggered motion sparingly and deliberately, only to draw attention. One orchestrated moment (a single page-load sequence or one reveal) lands better than scattered effects; fade-and-slide-up on every section and hover transitions on every card are the generic default and read as AI-generated. Motion answering a person's action (opening, expanding, confirming) is welcome when it shows what changed. For PDF output there is no motion — spend that effort on hierarchy.

**Copy.** A brief may not contain real content; copy can make a design feel as templated as the layout. See Writing below.

## The five AI-design clusters (calibration)

AI-generated design currently clusters around these traits:

1. **Cream + terracotta:** a warm cream background (near `#F4F1EA`) with a high-contrast serif display and a terracotta or warm-clay accent (often near `#D97757` — Anthropic's own Claude-interaction accent, so on a user's brief it reads as a tell).
2. **Black + acid green:** a near-black background with a single bright acid-green or vermilion accent.
3. **Broadsheet hairlines:** a broadsheet-style layout with hairline rules, zero border-radius, and dense newspaper-like columns.
4. **The SaaS card kit:** content chopped into identical rounded cards, one border-radius on everything regardless of hierarchy, the same soft grey shadow (`rgba(0,0,0,.1)`) under each, and gradient washes as decoration.
5. **Template chrome** that appears whatever the subject: a tracked-out ALL-CAPS eyebrow label above every heading; meta strings joined with middle dots ('A · B · C'); labels built as 'WORD — fragment' with a spaced em dash; tinted near-black (`#0B0B0B`, `#111`) standing in for black; a monospace face for small data labels; a '→' appended to link and button text.

All five are legitimate for some briefs, but they are defaults rather than choices and appear regardless of subject. Where the brief pins down a direction, follow it exactly — the brief's words always win, including when it asks for one of these looks. Where it leaves an axis free, don't spend that freedom on a default.

**Reconciling with the component library and house styles.** `components.md` ships mono eyebrows, middle-dot metas and numbered section labels because they are useful *when the content warrants them*; `house-styles.md` Swiss/NZZ and Editorial are, by definition, hairline broadsheets. Using them because a named house style calls for them is a choice. Using all of them on every report is trait 5. Pick per report: a numbered label only for sequential sections, a mono face only for actual data/metadata, one eyebrow at most per page level, real black (`#000`) or the house style's stated text colour rather than a tinted near-black invented on the spot.

## Process: plan → review against generic → build → critique

Work in two passes.

**Pass 1 — design plan.** From the brief, write a compact token system:
- **Color:** the core base palette as 4–6 named hex values.
- **Type:** the typefaces and their roles.
- **Layout:** a layout concept in one-sentence prose plus ASCII wireframes to compare options. Include alignment guidance — left, centred, justified?
- **Principles:** the high-level guidance for what makes this page unique.

**Review the plan against the generic default before building.** Ask: would I produce this same plan for any similar brief? (Mentally run a similar prompt and see whether you land in the same place.) If any part reads as the default rather than a choice made for this brief, revise it and state what changed and why. Only after confirming the plan's relative uniqueness, write code following the revised plan.

**Pass 2 — build.** Watch CSS selector specificity: classes that cancel each other (a type-based `.section` vs an element-based `.cta`) are easy to generate, especially for padding/margin between sections. Keep one source of truth for vertical rhythm.

**Critique.** Spend boldness in one place: let one element be the memorable thing and keep everything around it quiet and disciplined; cut decoration that does not serve the brief. Build to a quality floor without announcing it: responsive down to mobile, visible keyboard focus, reduced motion respected, visually accessible, harmonious palette. Screenshot and review your own output — a picture is worth 1000 tokens. Chanel's rule: before leaving the house, look in the mirror and remove one accessory. If there is somewhere to jot notes about what you tried, do so — it helps the next pass avoid repeating itself.

## Writing in design

Words appear in a design for one reason: to make it easier to understand and use. They are design content, not decoration; bring the same intentionality and minimalism to copy as to spacing and colour. Before writing anything, ask what the design needs to say and how best to say it so the reader can navigate.

- **Write from the reader's perspective.** Name things by what readers understand, not how the system is built — "manage notifications", not "webhook config". Describe what something is or does in plain terms rather than selling it. Specific and legible beats clever.
- **Active voice by default.** A call to action says exactly what happens: "Save changes", not "Submit". An action keeps the same name through the whole flow — "Publish" leads to "Published". Consistent vocabulary is how people learn their way around.
- **Failure and emptiness are moments for direction, not mood.** Explain what went wrong and how to fix it, in the interface's voice. Errors don't apologise and are never vague. An empty state is an invitation to act.
- **Tone:** conversational — plain verbs, sentence case, no filler, matched to brand and audience. Each written element does exactly one job.

For reports: chart titles state the conclusion ("Margins compressed for a third quarter"), not the variable ("Gross margin by quarter"). Section headings are findings. Source lines are specific. Captions add what the chart cannot say, never restate it.
