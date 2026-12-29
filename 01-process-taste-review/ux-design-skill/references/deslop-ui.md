# Deslop UI: cut until only the useful part is left

Source: [gwevans/skills, `deslop-ui`](https://github.com/gwevans/skills/blob/main/skills/deslop-ui/SKILL.md) by gwevans. Rules reworded and regrouped; the "When rules collide" section is ours.

Read before building a screen, and again when critiquing one. On an existing screen: go section by section, fix each miss, then delete more.

**Order of authority:** the user's request, then the project's own design rules, then the chosen direction, then this file.

## Text

- Remove text the user doesn't need in order to act. Sublabels are the first to go.
- Use the customer's words, and one term per concept on every surface. No codebase names or jargon unless the product is about that jargon.
- Useful but secondary explanation goes in a tooltip.
- State each fact once per page.
- One label per input. Add a second line only for an error, or for a requirement the user must know before submitting (password rules, date format). Keep those visible, not in a tooltip.
- Plain, literal copy. No slogans, cute headings or "X, not Y" lines.
- Buttons name the action: "Create invoice", never "Submit".
- No eyebrow labels, "01 / 02" numbering or all caps.
- Don't string words together with `·` or `|`. Separate them with layout.
- No ornamental characters such as `¶` or `§` in headings and lists.
- Never invent numbers ("6,000+ happy customers"). Show real data or the real product.

## Less UI

- Go as minimal as the task allows. A page should not feel busy.
- Drop counts, timestamps, KPI tiles and share bars the user can't act on.
- As few borders as possible, never one inside another.
- No coloured left border as an accent.
- Badges mark exceptions the user must notice, not the default state or plain metadata.
- Hierarchy comes from size and weight first. Colour carries meaning.
- No glows, gradients, pulsing dots or decorative icons.
- No sparkle icons and no emoji as icons. Pick icons by meaning, from one set.
- Hide sections that don't apply. Show an empty state with a button when the user can add the missing data, or when it usefully introduces a feature. Say what they will get from it.
- Upsell and promotional UI is exempt: it may use colour, repeat its button and appear early. Keep locked features visible.

## Layout

- Related items sit close; bigger gaps separate groups.
- Each control sits next to the thing it changes.
- Main content is above the fold on a 14-inch laptop. Check narrow widths too.
- One dominant element per view.
- Use the project's page container. Fill its width before wrapping or truncating, with no extra max-width on text. Short forms and standalone cards may be capped.
- Padding goes on the parent, not on each child.
- One alignment per section. Align exactly, and give sibling controls the same size.
- Style default scrollbars on inner lists and containers. Hide one only when another visible control scrolls the same content.
- No layout shift: reserve room for loading, hover and selected states. Never change font weight on selection.

## Behaviour

- The whole row is clickable, with a cue visible before hover.
- Summary first. Cap long lists with "Show more".
- One skeleton, shaped like the final layout. Never chain skeletons or flash an empty state while loading.
- One filled primary button per view.
- Never nest modals. Find another mechanism.
- Tabs and filters live in the URL, so a view survives refresh and can be shared.

## Consistency

- Reuse the existing component, and apply a change to every sibling page.
- Simple, not bland: keep one strong visual anchor.
- Show logos rather than names for brands, dependencies and integrations where possible.
- Monospace is for literal machine text (code, commands, IDs). Menu options use the body font.
- Charts: straight lines, square marks, and isolated points always drawn.

## Process

- Large redesign: draw about 3 options that differ in structure, not just styling, in a design tool if one is available. Wait for a choice before coding.
- Use installed design MCPs for product research.
- Critique your own screen and delete more before showing it.
- When UI goes, its dead code and plumbing go too.

## When rules collide

| This file says | Elsewhere in this skill | Do this |
|---|---|---|
| No gradients, colour only for meaning | Some recipes and brand palettes use a gradient or accent | Allowed when it is the brief's one named loud move or a brand rule. Never as filler. |
| Straight chart lines | `layout-math.md` rule 2 covers smoothed curves | Straight by default. If the project smooths, use a monotone curve. |
| No max-width on text | Long reading text needs a comfortable measure | Applies to product screens. Cap long-form prose at about 65-75 characters. |
| Logos instead of names | Icons need accessible names | Show the logo and keep the name as its accessible label. Keep visible text for obscure brands. |
| No eyebrows, numbering, caps | Other skills add them on purpose (e.g. `number-details`) | Only when the user asks, or when the order is real information. |

## Quick pass on a finished screen

Count each on the rendered page, then report before and after:

1. Filled primary buttons per view: 1
2. Borders inside borders: 0
3. Inputs with a sublabel that is neither an error nor a needed requirement: 0
4. Facts shown twice: 0
5. Badges on default states: 0
6. Eyebrows, decorative icons, sparkles, emoji icons: 0
7. Invented numbers: 0
8. Elements that move on hover, select or load: 0
