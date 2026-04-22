#!/usr/bin/env python3
"""Render multiple slide images concurrently from a manifest of prompts."""

from __future__ import annotations

import argparse
import concurrent.futures
import json
import os
import subprocess
import sys
import time
from dataclasses import dataclass
from pathlib import Path

SUPPORTED_SUFFIXES = {".png", ".jpg", ".jpeg", ".webp", ".bmp", ".gif", ".tif", ".tiff"}
DEFAULT_JOBS = 4


@dataclass(frozen=True)
class SlideTask:
    basename: str
    prompt: str


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description=(
            "Render many slide images in parallel by calling "
            "scripts/render_slide_via_gpt_image.sh for each prompt."
        )
    )
    parser.add_argument(
        "--manifest",
        required=True,
        help=(
            "Path to a JSON or JSONL manifest. Each item must include "
            "`basename` and either `prompt` or `prompt_file`."
        ),
    )
    parser.add_argument(
        "--output-dir",
        required=True,
        help="Directory where generated slide images will be saved.",
    )
    parser.add_argument(
        "--jobs",
        type=int,
        default=DEFAULT_JOBS,
        help=f"Maximum number of concurrent render jobs (default: {DEFAULT_JOBS}).",
    )
    parser.add_argument(
        "--retries",
        type=int,
        default=0,
        help="Number of retries per failed slide render (default: 0).",
    )
    parser.add_argument(
        "--retry-delay",
        type=float,
        default=5.0,
        help="Seconds to wait before retrying a failed slide (default: 5).",
    )
    parser.add_argument(
        "--skip-existing",
        action="store_true",
        help="Skip slides that already have matching output files in --output-dir.",
    )
    return parser.parse_args()


def read_manifest_items(path: Path) -> list[dict]:
    raw_text = path.read_text(encoding="utf-8")

    if path.suffix.lower() == ".jsonl":
        items = []
        for line_number, line in enumerate(raw_text.splitlines(), start=1):
            stripped = line.strip()
            if not stripped:
                continue
            try:
                items.append(json.loads(stripped))
            except json.JSONDecodeError as exc:
                raise ValueError(f"Invalid JSONL at line {line_number}: {exc}") from exc
        return items

    try:
        parsed = json.loads(raw_text)
    except json.JSONDecodeError as exc:
        raise ValueError(f"Invalid JSON manifest: {exc}") from exc

    if isinstance(parsed, list):
        return parsed

    if isinstance(parsed, dict) and isinstance(parsed.get("slides"), list):
        return parsed["slides"]

    raise ValueError("Manifest must be a JSON array, a JSON object with `slides`, or JSONL.")


def extract_basename(item: dict, index: int) -> str:
    for key in ("basename", "output_basename", "slide_id", "id", "name"):
        value = item.get(key)
        if isinstance(value, str) and value.strip():
            return value.strip()
    raise ValueError(f"Manifest item #{index} is missing `basename`.")


def extract_prompt(item: dict, manifest_dir: Path, index: int) -> str:
    prompt = item.get("prompt")
    prompt_file = item.get("prompt_file")

    if prompt and prompt_file:
        raise ValueError(
            f"Manifest item #{index} must use only one of `prompt` or `prompt_file`."
        )

    if isinstance(prompt, str) and prompt.strip():
        return prompt.strip()

    if isinstance(prompt_file, str) and prompt_file.strip():
        prompt_path = (manifest_dir / prompt_file).resolve()
        if not prompt_path.exists() or not prompt_path.is_file():
            raise ValueError(
                f"Manifest item #{index} references missing prompt_file: {prompt_path}"
            )
        loaded_prompt = prompt_path.read_text(encoding="utf-8").strip()
        if not loaded_prompt:
            raise ValueError(f"Manifest item #{index} has empty prompt_file: {prompt_path}")
        return loaded_prompt

    raise ValueError(f"Manifest item #{index} is missing `prompt` or `prompt_file`.")


def load_tasks(manifest_path: Path) -> list[SlideTask]:
    manifest_dir = manifest_path.parent.resolve()
    tasks = []

    for index, item in enumerate(read_manifest_items(manifest_path), start=1):
        if not isinstance(item, dict):
            raise ValueError(f"Manifest item #{index} must be an object.")
        basename = extract_basename(item, index)
        prompt = extract_prompt(item, manifest_dir, index)
        tasks.append(SlideTask(basename=basename, prompt=prompt))

    if not tasks:
        raise ValueError("Manifest contains no slide tasks.")

    return tasks


def has_existing_output(output_dir: Path, basename: str) -> bool:
    for candidate in output_dir.glob(f"{basename}-*"):
        if candidate.is_file() and candidate.suffix.lower() in SUPPORTED_SUFFIXES:
            return True
    return False


def render_one(
    script_path: Path,
    output_dir: Path,
    task: SlideTask,
    retries: int,
    retry_delay: float,
) -> tuple[bool, str]:
    command = [str(script_path), str(output_dir), task.basename, task.prompt]
    attempt = 0
    combined_output = ""

    while attempt <= retries:
        attempt += 1
        completed = subprocess.run(
            command,
            capture_output=True,
            text=True,
            env=os.environ.copy(),
            check=False,
        )
        combined_output = (completed.stdout or "") + (completed.stderr or "")
        if completed.returncode == 0:
            return True, combined_output.strip()

        if attempt <= retries:
            time.sleep(retry_delay)

    return False, combined_output.strip()


def main() -> int:
    args = parse_args()

    if args.jobs < 1:
        print("--jobs must be at least 1.", file=sys.stderr)
        return 1

    if args.retries < 0:
        print("--retries must be >= 0.", file=sys.stderr)
        return 1

    manifest_path = Path(args.manifest).expanduser().resolve()
    output_dir = Path(args.output_dir).expanduser().resolve()

    if not manifest_path.exists() or not manifest_path.is_file():
        print(f"Manifest not found: {manifest_path}", file=sys.stderr)
        return 1

    script_path = Path(__file__).resolve().with_name("render_slide_via_gpt_image.sh")
    if not script_path.exists():
        print(f"Missing render script: {script_path}", file=sys.stderr)
        return 1

    try:
        tasks = load_tasks(manifest_path)
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 1

    output_dir.mkdir(parents=True, exist_ok=True)

    if args.skip_existing:
        kept_tasks = []
        skipped = 0
        for task in tasks:
            if has_existing_output(output_dir, task.basename):
                skipped += 1
                print(f"[skip] {task.basename}: existing output found")
            else:
                kept_tasks.append(task)
        tasks = kept_tasks
        if not tasks:
            print(f"No work to do. Skipped {skipped} slide(s).")
            return 0

    print(f"Loaded {len(tasks)} slide(s) from {manifest_path}")
    print(f"Output dir: {output_dir}")
    print(f"Parallel jobs: {args.jobs}")

    failures = []
    started_at = time.time()

    with concurrent.futures.ThreadPoolExecutor(max_workers=args.jobs) as executor:
        future_to_task = {
            executor.submit(
                render_one,
                script_path,
                output_dir,
                task,
                args.retries,
                args.retry_delay,
            ): task
            for task in tasks
        }

        for future in concurrent.futures.as_completed(future_to_task):
            task = future_to_task[future]
            try:
                success, output = future.result()
            except Exception as exc:  # pragma: no cover
                success = False
                output = str(exc)

            if success:
                print(f"[done] {task.basename}")
            else:
                failures.append(task.basename)
                print(f"[fail] {task.basename}", file=sys.stderr)

            if output:
                stream = sys.stdout if success else sys.stderr
                print(output, file=stream)

    elapsed = time.time() - started_at
    print(f"Finished in {elapsed:.1f}s")

    if failures:
        print(
            f"Failed slides ({len(failures)}): {', '.join(sorted(failures))}",
            file=sys.stderr,
        )
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
