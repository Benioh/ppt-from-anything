# Style System

## Purpose
Separate deck workflow from deck style.

The workflow decides:
- what story to tell
- what slide roles are needed
- what each slide should say

The style profile decides:
- how the deck should look
- how much text each slide can carry
- whether the deck leans on photos, diagrams, or typography
- how each slide role should be rendered visually

## Runtime usage pattern
When generating a deck:
1. Choose exactly one style file from `references/styles/`.
2. Read the style file before planning the outline.
3. Extract a `style_contract`.
4. Use that `style_contract` to shape the outline, slide specs, and all image prompts.
5. Keep the same style active across the entire deck.

Do not mix multiple style files unless the user explicitly asks for a hybrid.

## What a style file must specify
A valid style file is a minimum-complete deck template. It must cover:

1. `Snapshot`
What the style is for, when to use it, when not to use it.

2. `Deck Defaults`
Overall narrative tone, pacing, typical text density, detail level, and slide-count bias.

3. `Visual Language`
Palette, backgrounds, spacing, typography feel, shapes, depth, contrast, and overall mood.

4. `Content Policy`
How many words belong on a slide, how many bullets are acceptable, whether slides should be skim-friendly or more detailed, and how labels, captions, and numbers should be treated.

5. `Layout System`
The small set of layouts that should repeat across the deck.

6. `Image And Diagram Policy`
When to use real photos, charts, maps, product renders, diagrams, icons, or abstract backgrounds.

7. `Slide Role Treatments`
How the major slide roles should look:
- title
- section divider
- explainer / architecture
- comparison / evidence
- example / case study
- conclusion / CTA

8. `Consistency Invariants`
What must always happen and what must never happen.

9. `Prompt Pack`
The style phrases that should be injected into every slide-generation prompt.

## Required operational fields
Each style file should make these values easy to extract:
- `style_id`
- `display_name`
- `text_density`
- `detail_level`
- `image_priority`
- `diagram_priority`
- `tone`
- `style_tokens`
- `prompt_block`
- `negative_constraints`

## Why this is the minimum-complete set
Adjectives alone are not enough.

For example:
- Bad: "premium, modern, clean"
- Good: "very low text density, one hero object per slide, black or white stage background, oversized headline, almost no bullet lists"

The style file must turn aesthetic intent into operational rules that can survive deck generation.

## Mapping from style to slide specs
The style file should influence:
- which slide roles appear more often
- how much text each slide role can carry
- whether the deck favors diagrams, photos, or large typography
- how title slides, deep-dive slides, and closing slides differ visually

This means style is not only decoration. It changes deck planning.

## Mapping from style to prompts
Every slide prompt should include:
- the style name
- the role treatment for that slide
- the style's `prompt_block`
- the style's `negative_constraints`
- the style's text policy

## Preset styles
Current presets:
- [references/styles/minimal-tech.md](styles/minimal-tech.md)
- [references/styles/apple-keynote-like.md](styles/apple-keynote-like.md)
- [references/styles/cinematic-photo-impact.md](styles/cinematic-photo-impact.md)
- [references/styles/red-patriotic-education.md](styles/red-patriotic-education.md)

## Creating new styles
When the user asks for a new style profile:
- read [references/create-style-template.md](create-style-template.md)
- create one new `.md` file inside `references/styles/`
- keep the same section structure as the presets
