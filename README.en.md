# ppt-from-anything

[中文版](README.md)

Turn arbitrary source material into an image-first 16:9 PowerPoint deck, with reusable style profiles to keep the whole presentation visually consistent.

## What This Is

This repository has two layers:

- a `skill` layer that tells the model how to turn raw material into a full deck
- a `tool` layer that generates slide images and assembles the final `.pptx`

It is designed for cases where you want to:

- convert articles, webpages, repos, notes, or mixed materials into PPT
- separate narrative planning from visual style selection
- accept an image-based deck rather than fully editable native PowerPoint layouts

## How The Skill Works

The skill now explicitly separates workflow from style:

- workflow lives in [`SKILL.md`](SKILL.md)
- style system rules live in [`references/style-system.md`](references/style-system.md)
- preset styles live in [`references/styles/`](references/styles/)
- new style authoring rules live in [`references/create-style-template.md`](references/create-style-template.md)

The mechanism is:

1. understand the source material
2. choose one style profile
3. distill that style file into a `style_contract`
4. use the `style_contract` to constrain deck pacing, text density, image/diagram balance, layout primitives, and slide-role treatments
5. generate one 16:9 slide image per slide
6. assemble the images into a `.pptx`

In other words, a style profile is not just an adjective list. It is a minimum-complete deck template.

## Preset Styles

- [`minimal-tech`](references/styles/minimal-tech.md): restrained technology style, diagram-friendly, good for product and technical narratives
- [`apple-keynote-like`](references/styles/apple-keynote-like.md): keynote-like launch style, very low text density, strong hero visuals
- [`cinematic-photo-impact`](references/styles/cinematic-photo-impact.md): photo-led storytelling style with maps, evidence panels, and visual impact
- [`red-patriotic-education`](references/styles/red-patriotic-education.md): Chinese-only patriotic education style for party-history, revolutionary-history, memorial, and civic-education decks

## Repository Contents

- [`SKILL.md`](SKILL.md): core workflow for planning decks, building prompts, and sequencing generation
- [`references/style-system.md`](references/style-system.md): defines what a style profile is and how it is used
- [`references/create-style-template.md`](references/create-style-template.md): explains how to author a new style profile
- [`references/styles/*.md`](references/styles/): reusable style profiles
- [`scripts/generate_image_via_responses.mjs`](scripts/generate_image_via_responses.mjs): saves generated images from the Responses API
- [`scripts/render_slide_via_gpt_image.sh`](scripts/render_slide_via_gpt_image.sh): wrapper for generating a single slide image
- [`scripts/render_slides_parallel.py`](scripts/render_slides_parallel.py): renders many slide images concurrently after prompts are ready
- [`scripts/build_pptx_from_images.py`](scripts/build_pptx_from_images.py): assembles ordered images into a 16:9 `.pptx`

## Requirements

- Node.js 18+
- Python 3.10+
- `python-pptx`
- `OPENAI_API_KEY`
- `RESPONSES_URL`

Install the Python dependency:

```bash
python3 -m pip install -r requirements.txt
```

Set environment variables:

```bash
cp .env.example .env
set -a
source .env
set +a
```

## How To Use The Skill

In Codex, the recommended pattern is:

1. Provide the source material.
This can be an article, repo, webpage, research note, or mixed input.

2. Specify a style.
For example:
`Use minimal-tech for an 8-slide deck`

Or describe the style you want:
`Make it feel like a restrained technology presentation with low text density and strong diagrams`

Or ask for a new style profile first:
`Create a new consulting-style template first, then build the deck with it`

3. Let the model follow the skill flow.
It should read [`SKILL.md`](SKILL.md), then the selected style file, then plan and generate.

4. Review slide images.
If one slide is weak, regenerate that slide instead of patching the PPT manually.

5. Assemble the final PPT.
Once the slide images are good, package them into a `.pptx`.

If the prompts are already written, the image-generation stage can run in parallel.
The intended path is to prepare a manifest file and use `scripts/render_slides_parallel.py` with `--jobs` to control concurrency.
The default concurrency is `4`. If you hit API rate limits, lower it explicitly.

## Command Line Usage

Generate one slide image:

```bash
scripts/render_slide_via_gpt_image.sh \
  outputs/slide-images \
  slide-01 \
  "Create a polished 16:9 presentation slide image. Deck style profile: 'minimal-tech'. Slide role: 'title'. Slide title: 'Embodied Multimodality'. Core message: 'A practical path from multimodal perception to embodied agents'. Layout: large headline with restrained technical visual. Visual composition: minimal bright technology layout with structured spacing. Text policy for this style: medium-low density, balanced detail. Role treatment: strong title with one quiet technical motif. Include only this slide text: title and one short subtitle. Style prompt block: bright restrained technology aesthetic, cool grayscale palette, cyan accent, generous whitespace, precise geometry. Avoid: photo collage, decorative clutter, poster-like overload."
```

Assemble a `.pptx` from generated images:

```bash
python3 scripts/build_pptx_from_images.py \
  --images-dir outputs/slide-images \
  --pattern 'slide-*.png' \
  --output outputs/deck.pptx
```

Render many slide images in parallel:

First prepare a `slides.json` manifest:

```json
[
  {
    "basename": "slide-01",
    "prompt_file": "prompts/slide-01.txt"
  },
  {
    "basename": "slide-02",
    "prompt_file": "prompts/slide-02.txt"
  }
]
```

Then run:

```bash
python3 scripts/render_slides_parallel.py \
  --manifest slides.json \
  --output-dir outputs/slide-images
```

The manifest supports two styles:

- `prompt`: inline prompt text
- `prompt_file`: load prompt text from a separate `.txt` or `.md` file

Also:

- the manifest can be a JSON array or JSONL
- use `--retries 1` or `--retries 2` to retry failed slides
- use `--skip-existing` to avoid regenerating slides that already exist
- pass `--jobs N` only when you want to override the default

## Creating New Style Profiles

Do not stop at adjectives like “clean”, “modern”, or “premium”.

A usable style profile should specify:

- whether the deck is low-text or high-text
- how much detail a normal slide can carry
- whether it is photo-led, diagram-led, typography-led, or balanced
- which layouts should repeat across the deck
- how title, section, explainer, comparison, case-study, and conclusion slides should look
- what the model must avoid

Start here:

- [`references/create-style-template.md`](references/create-style-template.md)
- [`references/styles/minimal-tech.md`](references/styles/minimal-tech.md)
- [`references/styles/apple-keynote-like.md`](references/styles/apple-keynote-like.md)
- [`references/styles/cinematic-photo-impact.md`](references/styles/cinematic-photo-impact.md)
- [`references/styles/red-patriotic-education.md`](references/styles/red-patriotic-education.md)

## Project Structure

```text
.
├── README.md
├── README.en.md
├── requirements.txt
├── .env.example
├── SKILL.md
├── references/
│   ├── create-style-template.md
│   ├── style-system.md
│   └── styles/
│       ├── apple-keynote-like.md
│       ├── cinematic-photo-impact.md
│       ├── minimal-tech.md
│       └── red-patriotic-education.md
└── scripts/
    ├── build_pptx_from_images.py
    ├── generate_image_via_responses.mjs
    ├── render_slides_parallel.py
    └── render_slide_via_gpt_image.sh
```

## Notes

- The final deck is image-based rather than a fully native editable slide layout
- `OUTER_MODEL` defaults to `gpt-5.4`
- `IMAGE_MODEL` defaults to `gpt-image-2`
- Style consistency comes from the markdown profiles in `references/styles/`, not from hardcoded aesthetic text in the workflow
