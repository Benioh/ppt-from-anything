# Create A Style Template

## Goal
Create a new style profile that is specific enough to keep an entire image-based PPT deck visually consistent.

The output should be one markdown file under `references/styles/`.

## Input brief to collect or infer
Before writing the style file, determine:
- the deck's intended audience
- the emotional tone
- whether the deck should feel restrained, premium, dramatic, editorial, playful, institutional, or technical
- the desired text density
- the desired detail level
- whether the deck should be photo-led, diagram-led, typography-led, or balanced
- what kinds of source materials the style should handle well
- which slide roles should feel especially strong

If the user does not answer all of these, infer the rest from the style request.

## Authoring rules
- Write operational rules, not vague adjectives.
- Translate every abstract taste word into visible layout behavior.
- Define both positive rules and negative constraints.
- Specify how title slides, analysis slides, and closing slides should differ.
- Keep one style internally coherent. Do not mix unrelated aesthetics.
- Make the text policy explicit. A style is incomplete if it does not say how much text is allowed.
- Make the image policy explicit. A style is incomplete if it does not say whether the deck should prefer photos, diagrams, charts, maps, or abstract compositions.

## Minimum-complete structure
Use this exact section structure:

1. Frontmatter
2. `# Style Name`
3. `## Snapshot`
4. `## Deck Defaults`
5. `## Visual Language`
6. `## Content Policy`
7. `## Layout System`
8. `## Image And Diagram Policy`
9. `## Slide Role Treatments`
10. `## Consistency Invariants`
11. `## Prompt Pack`

## Frontmatter fields
Use these fields:

```yaml
---
style_id: your-style-id
display_name: Human Readable Name
text_density: very-low | low | medium-low | medium | high
detail_level: skim | balanced | detailed
image_priority: low | medium | high
diagram_priority: low | medium | high
---
```

## Copy-paste scaffold

```md
---
style_id: your-style-id
display_name: Human Readable Name
text_density: medium-low
detail_level: balanced
image_priority: medium
diagram_priority: medium
---

# Human Readable Name

## Snapshot
- Best for:
- Avoid for:
- Audience fit:
- One-line promise:

## Deck Defaults
- Narrative tone:
- Pacing:
- Slide-count bias:
- Core balance:

## Visual Language
- Mood:
- Palette:
- Background treatment:
- Typography feel:
- Spacing and grid:
- Shapes and depth:

## Content Policy
- Title length:
- Subtitle usage:
- Bullets per slide:
- Bullet length:
- Numbers and labels:
- Caption policy:
- Text-to-image balance:

## Layout System
- Preferred layout 1:
- Preferred layout 2:
- Preferred layout 3:
- Preferred layout 4:

## Image And Diagram Policy
- Photo usage:
- Diagram usage:
- Data visualization:
- Iconography:
- Cropping and framing:

## Slide Role Treatments
### Title slide
- 

### Section divider
- 

### Explainer / architecture
- 

### Comparison / evidence
- 

### Example / case study
- 

### Conclusion / CTA
- 

## Consistency Invariants
### Always
- 

### Avoid
- 

## Prompt Pack
- `style_tokens`:
- `prompt_block`:
- `negative_constraints`:
```

## Quality bar
A good style file lets the model answer all of these without guessing:
- How many words can fit on a normal slide?
- Is the deck mainly driven by photos, diagrams, or typography?
- What are the 3 to 5 layouts that should repeat?
- How should a title slide look different from an evidence slide?
- What should the model avoid generating?

If any answer is missing, the style file is still too vague.

## Validation checklist
Mentally test the style against these slide types:
- a title slide
- a section divider
- a system / method slide
- a comparison / evidence slide
- an example / case slide
- a conclusion slide

If the style produces six slides that still feel like the same deck, the template is probably strong enough.
