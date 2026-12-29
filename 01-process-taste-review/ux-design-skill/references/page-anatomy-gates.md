# Page anatomy and gates: build from the visitor's job, then prove it

Source: [Nutlope/hallmark](https://github.com/Nutlope/hallmark) v2.0.0 by Together AI, MIT licence ([notice](hallmark-LICENSE.txt)). Selected, reworded and regrouped. "When rules collide" and the linter notes are ours. Rules already in `deslop-ui.md` are not repeated here.

For **websites and landing pages**. On product screens use only: Material, Hard floor, Redesign and Cold review. Same order of authority as `deslop-ui.md`: the user, the project's design rules, the chosen direction, then this file.

## 1. Material before layout

List three things before choosing a layout:

- **Real:** names, numbers, places, dates, prices and quotes the user supplied.
- **Pictures:** what the page can show, and where each one comes from.
- **Absent:** proof nobody gave (logos, testimonials, metrics). It stays absent.

If the product exists and can be reached, run it and capture it. Build a mock only when it doesn't run yet or a capture would expose private data. Real photos lead; a page about words leads with type and facts. Never use an empty box, a drawn stand-in or a row of identical marks as a picture.

Then name the **signature**: the one real thing a visitor would remember. Put it on the first screen. It should be the brief's loud move, not a second one.

## 2. Anatomy by job

Name what the visitor came to do. That decides where the action sits, which sections exist and how the page ends.

| Job | Action | Sections that belong | Ends on |
|---|---|---|---|
| Subscribe | Email field in the hero | Latest issue, who writes it, archive | Field again, or the archive |
| Book | Date and time picker, or next free slots | The room or food, menu or timetable, directions | Hours, address, booking |
| Visit | Today's hours and address | What's on now, what's next, getting there | Visit information |
| Attend | Tickets; date and place as the headline | Lineup, schedule, ticket tiers, travel | Tickets or questions |
| Buy | Product, options and price together | Range, product in use, how it's made, delivery | The offer or guarantee |
| Try an app | Store or download buttons under the headline | Real screens as named moments, platforms | Download beside a last screen |
| Sign up (SaaS, API) | Start free, or the install command | Product at work, code or integration, pricing, questions | The same action, short |
| Hire | Plain contact details | The work itself, one case opened, services | Contact details |
| Join | Join, or "your first visit" | What a session is like, when and where, prices | First visit or membership |
| Listen | Listen, watch or order buttons | The release, dates, earlier work | Dates or catalogue |

- An email sign-up is a natural close only for subscribe, join, attend, listen and visit, or when the user asks for one.
- **Swap test:** put a competitor's name on the page. If the headings and section order still work, it has no anatomy of its own. Change it.
- Don't default to hero, three features, call to action, footer.
- Don't use the same composition in two neighbouring sections.

## 3. Hard floor

Never ship with one of these open:

- Body text under 4.5:1; large text, icons, focus rings or field edges under 3:1.
- An interactive element with no `:focus-visible`, or a focus ring that fades in.
- Motion with no `prefers-reduced-motion` fallback.
- Content hidden until JavaScript runs. Scope it: `.js .reveal { opacity: 0 }`.
- `transition: all`, or animating `width`, `height`, `top` or `left`.
- Sideways scroll at any width from 320 to 1920. Fix the element that is too wide. Don't put `overflow-x: hidden` or `clip` on `html` or `body`: it cuts off content people can't reach. Clip decorative bleed on its own section with `overflow-x: clip`.
- A bare `1fr` track holding images. Use `minmax(0, 1fr)`.
- A hero sized in `vh`. Use `svh` or `dvh`.
- A button label or main nav link that wraps.
- Text covered by another element, or a broken image.
- An invented metric, quote, logo or outcome. **A form that says "Sent" with no request behind it counts.** Until it is wired, show no success state and name the missing endpoint in the handoff.
- Moving content past 5 seconds with no pause control.

## 4. Defaults to break or justify

These aren't always wrong. Keep one only with a reason about *this* page, and say so in the summary. More than three exceptions means the direction needs rethinking.

- One word in a headline set apart by colour, weight, italic or highlight.
- Cream paper, high-contrast serif and a terracotta accent together.
- A framework's stock palette, or a system or default UI face as the display type.
- Pure `#000` or `#fff` as the page's ink or paper.
- Monospace used for flavour on labels.
- A photo wall: photographs over about a third of the page below the hero.
- The same fact in four or more sections.
- The same hover lift on every card, or hover effects on things that aren't clickable.
- Rotated text, scroll cues, version pills, or weather and city strips.

**Deleting an eyebrow:** first check whether it was the clearer line. "Opening hours" above "When to find us" should leave "Opening hours" as the heading.

## 5. Numbers to measure

Measure the rendered page at 1440 x 900 unless stated.

| Check | Target |
|---|---|
| Headline, one sentence, main action and visual's focal point | All visible at 1280 x 800 |
| Hero headline / supporting sentence | 7 words or fewer / 12 or fewer |
| Words in any one screen | About 80 or fewer |
| Hero visual | At least 60% of screen height, centre within 60px of the text's centre |
| Empty band under the hero content | 160px or less |
| Section heading | 40px or larger |
| Section body width | At least 75% of the container |
| Gap between sections | 120px or more and varied; 64px where the background changes |
| Space above a heading / below it | At least 2:1 |
| Accent area in one view | About 5%, unless the direction commits to colour |
| Container at 1920 | Capped at 1360-1520px, centred, no added columns |
| Running text / functional text | At least 12px / 11px; body 16px |

A thin section needs a bigger visual, a wider body or larger type. Never pad it with copy.

## 6. Hero first, then the page

1. Build only the nav and hero. Render at 1280, 1440, 1920 and 375 wide.
2. Get a **cold review** (below) and fix it.
3. Build the rest. Check at 320, 375, 768, 1280, 1440 and 1920.
4. Get one more cold review of the full page.

**Cold review:** use a subagent with no build history. Give it the screenshots, page source, one-sentence idea and this file, but no explanations. It opens with one word:

- `recapture`: a screenshot is blank or wrong.
- `rebuild`: the first screen misses the idea.
- `fix`: at most eight findings, worst first, each with a location.
- `ship`: nothing owed.

It also answers: *does the stated idea describe the page in front of you, and what is the largest gap?* Fix, recapture and mark each finding resolved, partial or unresolved. One round is enough unless it said `rebuild` or found a hard-floor failure. With no subagent, re-read the page cold and say the review was done in-thread.

## 7. Redesigning an existing page

Agree the depth and don't blend them:

| Depth | Stays | Changes |
|---|---|---|
| Polish | Layout and visual system | Only named defects |
| Restyle | Layout | Colour, type, radius, motion, controls |
| Full | Content and wiring | Visual system and composition |

- **Before editing, record** screenshots and every link, form, field name, handler, route, id, test hook, script, heading and figure.
- **After, compare.** Anything missing is restored or listed as dropped, with a reason.
- Keep facts as found, and list unproven claims for the owner to verify. Never reword terms, disclaimers or consent text.
- A chosen brand stays: logo, named colours, own typeface. Read its values from files or the live site, never from memory.
- Delete no file or route without approval, and edit no test to make the redesign pass.
- Run the project's type check, build and tests. Ask the reviewer what the old page did better.
- Hand off: kept (counts), changed, dropped, reworded lines before and after.

An **audit** reports the same findings and changes nothing.

## When rules collide

| This file says | Elsewhere in this skill | Do this |
|---|---|---|
| Avoid cream, serif and terracotta together | `craft-principles.md` cites claude.com for all three | Learn the roles and restraint, not the look. Change at least one unless the brand owns it. |
| Accent about 5% of a view | `craft-principles.md` allows up to about 10% | Aim for 5; 10 is the ceiling. |
| Tint pure black and white | `craft-principles.md` keeps pure black for poster moves | Tint by default. Pure values are fine for a brand or a poster move. |
| 120px section gaps, 80 words, 40px headings | Tools and dashboards are dense on purpose | Marketing pages only. |
| Section body fills 75% of the container | `deslop-ui.md` caps long prose at 65-75 characters | The section fills the width; the prose inside keeps its measure. |
| Give a reason and keep a default | `deslop-ui.md` bans eyebrows, caps and numbering | `deslop-ui.md` wins. |

## Optional: Hallmark's linter

`sloplint.mjs` checks HTML and CSS for many of these. Static mode needs Node 18+ and no packages. This is third-party code, so pin the commit these notes were tested on:

```bash
git clone https://github.com/Nutlope/hallmark /tmp/hallmark
git -C /tmp/hallmark checkout 04977e15f3dfd6ee4b74c887dac3eb52665d6c92
node /tmp/hallmark/skills/hallmark/scripts/sloplint.mjs path/to/index.html
```

- Ignore gate 20: it only asks for Hallmark's own stamp.
- Treat its `REFLEX` and `WARN` lines as questions. Gates 48 and 24a assume a token block.
- A clean run isn't proof of a good page. Section 5 and the cold review still apply.
- `--render` also needs `puppeteer-core` and Chrome. Any browser can take the section 5 measurements instead.
- For the full tool with its fifty themes, install Hallmark itself.
