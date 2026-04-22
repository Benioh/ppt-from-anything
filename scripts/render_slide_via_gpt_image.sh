#!/usr/bin/env bash
set -euo pipefail

if [[ $# -lt 3 ]]; then
  cat >&2 <<'EOF'
Usage:
  render_slide_via_gpt_image.sh <output_dir> <output_basename> <prompt...>

Requires:
  OPENAI_API_KEY and RESPONSES_URL must already be set in the environment.

Example:
  render_slide_via_gpt_image.sh /tmp/slides slide-03 \
    "Create a polished 16:9 presentation slide image ..."
EOF
  exit 1
fi

OUTPUT_DIR="$1"
OUTPUT_BASENAME="$2"
shift 2
PROMPT="$*"

: "${OPENAI_API_KEY:?OPENAI_API_KEY must be set in the environment}"
: "${RESPONSES_URL:?RESPONSES_URL must be set in the environment}"

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SCRIPT="$SCRIPT_DIR/generate_image_via_responses.mjs"

OPENAI_API_KEY="$OPENAI_API_KEY" \
RESPONSES_URL="$RESPONSES_URL" \
OUTPUT_DIR="$OUTPUT_DIR" \
OUTPUT_BASENAME="$OUTPUT_BASENAME" \
node "$SCRIPT" "$PROMPT"
