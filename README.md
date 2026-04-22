# ppt-from-anything

Minimal toolkit for turning generated slide images into a 16:9 PowerPoint deck, with optional slide-image generation through the Responses API.

## What It Includes

- `scripts/build_pptx_from_images.py`: assemble ordered slide images into a widescreen `.pptx`
- `scripts/generate_image_via_responses.mjs`: save streamed image outputs from the Responses API
- `scripts/render_slide_via_gpt_image.sh`: small wrapper for rendering one slide image from a prompt

## Requirements

- Node.js 18+
- Python 3.10+
- `python-pptx` for deck assembly
- `OPENAI_API_KEY` and `RESPONSES_URL` for image generation

## Quick Start

Install the Python dependency:

```bash
python3 -m pip install -r requirements.txt
```

Create and load environment variables if you want to generate slide images:

```bash
cp .env.example .env
set -a
source .env
set +a
```

Generate one slide image:

```bash
scripts/render_slide_via_gpt_image.sh \
  outputs/slide-images \
  slide-01 \
  "Create a polished 16:9 presentation slide image about multimodal learning with a strong title, three short bullets, and a clean diagram."
```

Build a `.pptx` deck from ordered images:

```bash
python3 scripts/build_pptx_from_images.py \
  --images-dir outputs/slide-images \
  --pattern 'slide-*.png' \
  --output outputs/deck.pptx
```

## Project Structure

```text
.
├── README.md
├── requirements.txt
├── .env.example
├── SKILL.md
└── scripts/
    ├── build_pptx_from_images.py
    ├── generate_image_via_responses.mjs
    └── render_slide_via_gpt_image.sh
```

## Notes

- The final deck is image-based. Slides are not exported as fully editable native PowerPoint layouts.
- `OUTER_MODEL` defaults to `gpt-5.4` and `IMAGE_MODEL` defaults to `gpt-image-2`, both configurable via environment variables.
