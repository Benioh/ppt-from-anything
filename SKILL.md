---
name: ppt-from-anything
description: Create a polished presentation deck from arbitrary source material by planning a narrative, generating one 16:9 slide image per slide, and assembling the images into a .pptx file. Use when the user wants a PPT from an article, webpage, document, prompt, repo, notes, or mixed materials and an image-based deck is acceptable.
---

# PPT From Anything

## Purpose
Create a presentation deck from arbitrary source material.

This skill is **strictly image-first**:
1. understand the source
2. plan the narrative
3. generate one polished **16:9 slide image** per slide using GPT image generation
4. assemble those images into a final `.pptx`

Do **not** build the actual deck as a native editable-slide layout first.
The only native PPT authoring step is the final deterministic assembly that places one generated full-slide image onto each page.

The goal is not literal transcription. Transform raw material into a deck a human could actually present.

## Prerequisites
Before generating any slide image, make sure these environment variables are already set in the active shell:
- `OPENAI_API_KEY`
- `RESPONSES_URL`

This skill does not ship credential values or endpoint values.
Both bundled image-generation scripts fail fast if either variable is missing.
Example commands below assume the current working directory is the skill root.

## When to use
Use this skill when the user wants to:
- turn notes, an article, a webpage, a repo, or mixed material into a PPT
- auto-generate a slide deck with a coherent narrative
- produce a visually consistent presentation quickly
- create a deck where image-based slides are acceptable

## When not to use
Do not use this skill when:
- the user only wants a textual summary
- the user explicitly needs fully editable native slide elements instead of image-based slides
- the material is too thin and the user really only needs one image, not a deck

## Core principles
- Understand the source before designing slides.
- Infer the likely audience, tone, and presentation goal.
- Keep each slide focused on exactly one dominant idea.
- Prefer presentation-friendly abstraction over copy-paste.
- Keep slide text sparse.
- Make slide images look like real presentation pages, not generic illustrations.
- Maintain visual consistency across the whole deck.
- Generate slides in **16:9** from the start so PPT assembly stays simple and lossless.

## Supported inputs
This skill can work from:
- a short paragraph or prompt
- a long article
- a webpage
- a document
- a codebase or project folder
- mixed materials from multiple sources

## Final output
The normal output is:
1. a `.pptx` deck assembled from slide images
2. one generated slide image per slide
3. a deck outline or slide spec summary
4. optional speaker notes or prompt log when useful

Important:
- every content slide must originate from a GPT-generated slide image
- the `.pptx` is a container that preserves slide order and presentation format
- do not substitute native editable slide composition for the intended image-generation workflow

## Workflow

### 1) Normalize the source material
Turn the source into a unified internal representation.

Depending on source type:
- paragraph/article: extract claims, structure, examples, conclusion
- webpage: extract identity, sections, positioning, trust signals, CTA
- codebase: infer problem solved, architecture, modules, flow, usage, strengths
- technical paper/doc: extract background, problem, method, setup, results, takeaways
- mixed sources: merge, deduplicate, and resolve contradictions

If the source is noisy, prioritize presentation-worthy material.

### 2) Infer presentation intent
Infer:
- target audience
- tone
- use case
- deck type
- language
- depth level

Common deck types:
- executive overview
- product intro
- technical architecture review
- educational explainer
- research summary
- project showcase
- pitch deck
- retrospective / postmortem

Defaults:
- concise, professional, presentation-ready narrative
- 6 to 10 slides for short or medium material
- 10 to 15 slides for large or technical material

### 3) Plan the deck
Create an outline before generating any images.

For each slide, define:
- slide number
- slide role
- title
- one core message
- supporting points
- recommended visual composition
- approximate text density
- transition relation to the previous slide

Typical roles:
- title page
- agenda / framing
- problem
- context
- architecture / method
- workflow / pipeline
- comparison
- results
- case study
- conclusion
- next steps

### 4) Build slide specs
For every slide, create a `slide_spec` with:
- `title`
- `slide_role`
- `core_message`
- `bullets`
- `visual_scene`
- `layout_type`
- `style_tokens`
- `text_elements`
- `image_prompt`
- `speaker_note`

Keep one dominant idea per slide.

### 5) Generate slide images
Generate one 16:9 presentation-style image per slide.

This is a **required step for every slide in the deck**.
Do not skip image generation and replace it with manual native PPT composition.

Each prompt should explicitly specify:
- this is a presentation slide
- 16:9 composition
- clear hierarchy
- sparse readable text
- the intended layout
- the intended diagram / visual metaphor
- the shared deck style

### 6) Quality check slides
Check each slide image for:
- correct title / labels
- obvious text corruption
- layout clarity
- consistency with the deck
- message alignment with the outline
- redundancy across slides

If a slide is weak:
- regenerate only that slide
- simplify text
- strengthen layout instructions
- reduce ambiguity

### 7) Assemble the PPT
Create a **16:9 PPT deck** and place one generated image per slide.

This step should be deterministic. Use the bundled assembly script rather than rebuilding the logic ad hoc each time.

Important:
- each slide in the final `.pptx` should be a full-slide generated image
- the assembly layer should not introduce a new bespoke visual layout
- if a slide looks wrong, regenerate the source image and rebuild the deck


## GPT image generation method

### Important: use the wrapped Responses API path
For slide rendering:
- **do not** prefer `/v1/images/generations`
- use **Responses API** via `/v1/responses`
- use the bundled `scripts/generate_image_via_responses.mjs`
- let `gpt-5.4` drive the image tool
- use `gpt-image-2` for the image tool model
- keep `stream: true`
- do **not** write API keys or endpoint URLs into the skill or repo; pass them via env

For repeatable use inside this skill, prefer the bundled wrapper:
- `scripts/render_slide_via_gpt_image.sh`

Example:

```bash
scripts/render_slide_via_gpt_image.sh \
  /absolute/path/to/slide-images \
  slide-03 \
  "Create a polished 16:9 presentation slide image in a clean modern keynote style. Slide title: 'System Architecture'. Core message: 'Three-layer pipeline from ingestion to serving'. Layout: left text, right architecture diagram. Visual composition: clean boxes and arrows, subtle gradient background, restrained labels, presentation-ready hierarchy. Include only sparse slide text: title, 3 short bullets, and 4 short module labels. High readability, clean spacing, consistent palette with previous slides, no clutter, no dense paragraphs."
```

Equivalent raw command shape:

```bash
OUTPUT_DIR='/absolute/path/to/slide-images' \
OUTPUT_BASENAME='slide-03' \
node scripts/generate_image_via_responses.mjs \
"Create a polished 16:9 presentation slide image in a clean modern keynote style. Slide title: 'System Architecture'. Core message: 'Three-layer pipeline from ingestion to serving'. Layout: left text, right architecture diagram. Visual composition: clean boxes and arrows, subtle gradient background, restrained labels, presentation-ready hierarchy. Include only sparse slide text: title, 3 short bullets, and 4 short module labels. High readability, clean spacing, consistent palette with previous slides, no clutter, no dense paragraphs."
```

### Practical rules for slide generation
- Generate **one slide per call**.
- Every slide in the final deck should come from one such image-generation call.
- Save files with stable names like `slide-01`, `slide-02`, ...
- Reuse the same `style_tokens` across the whole deck.
- Keep text density low; generated slide text degrades quickly when overloaded.
- Ask for presentation layout explicitly, not just “an illustration about X”.
- If a slide contains numbers, labels, or headings that matter, keep them short.
- When one slide fails, regenerate that slide only.
- Native PPT editing is only for final assembly, not for designing slide contents.

### Prompt skeleton
Use this skeleton and fill in the fields from the slide spec:

```text
Create a polished 16:9 presentation slide image in a clean modern keynote style.
Slide title: "{title}".
Core message: "{core_message}".
Layout: {layout_type}.
Visual composition: {visual_scene}.
Include only sparse, presentation-friendly text: {text_elements}.
Style tokens: {style_tokens}.
High readability, clean spacing, professional finish, consistent with the rest of the deck, no clutter, no dense paragraphs, no poster-like overload.
```

## How to assemble many slide images into a `.pptx`

### The key simplification
Make every generated slide already be **16:9**.

If every slide image is already 16:9, PPT assembly becomes trivial:
- create a widescreen presentation
- add a blank slide for each image
- place the image at `(0, 0)`
- set image width and height to the full slide size
- preserve the image order

This is much more reliable than trying to build editable layouts from scratch.

### Use the bundled script
Use:
- `scripts/build_pptx_from_images.py`

It does the deterministic part:
- sorts images in slide order
- creates a 16:9 deck
- adds one blank slide per image
- stretches each slide image to the full page
- saves the final `.pptx`

Example:

```bash
python3 scripts/build_pptx_from_images.py \
  --images-dir /absolute/path/to/slide-images \
  --pattern 'slide-*.png' \
  --output /absolute/path/to/final-deck.pptx
```

Dependency note:
- the assembly script requires `python-pptx`
- if import fails, install it in the active environment with `pip install python-pptx` and rerun

### Assembly rules
- Prefer PNG output for slide images.
- Keep filenames zero-padded: `slide-01.png`, `slide-02.png`, ...
- Keep all slides the same aspect ratio.
- Do not mix random image sizes if the slides are supposed to be full-bleed.
- Preserve outline order exactly.
- If a slide must be replaced, regenerate the image and rebuild the deck; do not hand-patch the PPT unless necessary.

### If many images must be reassembled repeatedly
Use a stable workflow:
1. generate all slide images into one folder
2. inspect them visually
3. regenerate only weak slides
4. rerun the assembly script
5. deliver the rebuilt `.pptx`

This makes iteration cheap and deterministic.

## Slide text rules
Preferred per slide:
- 1 short title
- 0 to 1 subtitle
- 2 to 4 short bullets or labels
- concise numeric highlights
- short module names or captions

Avoid:
- long paragraphs
- large tables
- long code blocks
- citation-heavy slides
- formula-heavy layouts unless central

## Visual consistency rules
All slides in one deck should share:
- one palette family
- one typography feel
- one icon / diagram logic
- one density level
- one overall presentation style

Good default:
- clean modern keynote-style presentation
- high readability
- restrained professional polish

## Source-type guidance

### Short paragraph
Expand to a small deck:
1. title
2. key idea
3. decomposition
4. example / scenario
5. takeaway

### Article
Do not mirror sections blindly. Convert into:
- topic framing
- thesis
- main arguments
- evidence / examples
- conclusion

### Webpage
Extract:
- identity
- audience
- features
- differentiation
- trust signals
- conclusion / CTA

### Code project
Focus on:
- what problem it solves
- system architecture
- input/output flow
- major modules
- developer workflow
- standout decisions
- demo / usage summary

Do not paste large code blocks into slide images.

### Research / technical paper
Prefer:
- background
- problem
- method
- pipeline
- experiment setup
- results
- implications
- limitations

## Default deck shapes

### Short source
Use 6 slides:
1. title
2. context
3. core idea
4. structure / workflow
5. example / impact
6. conclusion

### Medium source
Use 8 slides:
1. title
2. overview
3. problem
4. approach
5. key components
6. example / results
7. implications
8. conclusion

### Large or technical source
Use 10 to 12 slides:
1. title
2. agenda
3. background
4. problem
5. architecture
6. pipeline
7. component deep dive
8. results / comparison
9. case study
10. conclusion
11. roadmap
12. appendix-style summary if needed

## Failure recovery
If the first draft is weak:
- reduce page count
- simplify slide roles
- lower text density
- switch from literal representation to conceptual visualization
- regenerate problematic slides individually
- prioritize readability over decorative richness

## Output contract
Return:
- the generated `.pptx`
- the slide images folder or named slide image files
- optional outline summary
- optional per-slide notes
- optional prompt log when useful

## Success criteria
A successful deck:
- is coherent from start to finish
- reflects the source accurately
- looks like a real presentation, not random art
- keeps each slide focused on one idea
- preserves style consistency
- is ready for human presentation with minimal further editing
