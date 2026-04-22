#!/usr/bin/env node

import { mkdir, writeFile } from "node:fs/promises";
import path from "node:path";

const endpoint = process.env.RESPONSES_URL;
const authToken = process.env.OPENAI_API_KEY;
const outerModel = process.env.OUTER_MODEL ?? "gpt-5.4";
const imageModel = process.env.IMAGE_MODEL ?? "gpt-image-2";
const outputDir = path.resolve(process.env.OUTPUT_DIR ?? "outputs");
const outputBasename = process.env.OUTPUT_BASENAME ?? "generated-image";
const prompt = process.argv.slice(2).join(" ").trim();

if (!authToken) {
  throw new Error("OPENAI_API_KEY must be set in the environment.");
}

if (!endpoint) {
  throw new Error("RESPONSES_URL must be set in the environment.");
}

if (!prompt) {
  throw new Error("Prompt text is required.");
}

const body = {
  model: outerModel,
  stream: true,
  input: [
    {
      role: "user",
      content: [{ type: "input_text", text: prompt }],
    },
  ],
  tools: [
    {
      type: "image_generation",
      model: imageModel,
      size: "1536x1024",
      quality: "high",
    },
  ],
};

function detectExtension(buffer) {
  if (
    buffer.length >= 8 &&
    buffer[0] === 0x89 &&
    buffer[1] === 0x50 &&
    buffer[2] === 0x4e &&
    buffer[3] === 0x47 &&
    buffer[4] === 0x0d &&
    buffer[5] === 0x0a &&
    buffer[6] === 0x1a &&
    buffer[7] === 0x0a
  ) {
    return "png";
  }

  if (buffer.length >= 3 && buffer[0] === 0xff && buffer[1] === 0xd8 && buffer[2] === 0xff) {
    return "jpg";
  }

  if (
    buffer.length >= 12 &&
    buffer.toString("ascii", 0, 4) === "RIFF" &&
    buffer.toString("ascii", 8, 12) === "WEBP"
  ) {
    return "webp";
  }

  return "bin";
}

function normalizeBase64(value) {
  if (typeof value !== "string") {
    return null;
  }

  const trimmed = value.trim();
  if (!trimmed) {
    return null;
  }

  const dataUrlMatch = trimmed.match(/^data:.*?;base64,(.+)$/);
  return dataUrlMatch ? dataUrlMatch[1] : trimmed;
}

function sanitizeBasename(value) {
  const sanitized = String(value)
    .trim()
    .toLowerCase()
    .replace(/[^a-z0-9]+/g, "-")
    .replace(/^-+|-+$/g, "")
    .slice(0, 48);

  return sanitized || "generated-image";
}

function collectImageBase64(eventPayload) {
  const candidates = [
    eventPayload?.item,
    eventPayload?.output_item,
    eventPayload?.response?.output?.[eventPayload?.output_index],
    eventPayload?.data,
  ];

  for (const candidate of candidates) {
    if (
      candidate &&
      candidate.type === "image_generation_call" &&
      candidate.result
    ) {
      return normalizeBase64(candidate.result);
    }
  }

  return null;
}

function takeNextSseEvent(bufferedText) {
  const match = /\r?\n\r?\n/.exec(bufferedText);
  if (!match || match.index === undefined) {
    return { rawEvent: null, rest: bufferedText };
  }

  const rawEvent = bufferedText.slice(0, match.index);
  const rest = bufferedText.slice(match.index + match[0].length);
  return { rawEvent, rest };
}

function parseSseEvent(rawEvent) {
  let eventName = "";
  const dataLines = [];

  for (const line of rawEvent.split(/\n/)) {
    if (!line || line.startsWith(":")) {
      continue;
    }

    if (line.startsWith("event:")) {
      eventName = line.slice("event:".length).trim();
      continue;
    }

    if (line.startsWith("data:")) {
      dataLines.push(line.slice("data:".length).trimStart());
    }
  }

  const data = dataLines.join("\n");
  if (!data || data === "[DONE]") {
    return null;
  }

  try {
    const payload = JSON.parse(data);
    return {
      eventName: eventName || payload.type || "",
      payload,
    };
  } catch (error) {
    return {
      eventName,
      payload: { raw: data, parse_error: error.message },
    };
  }
}

async function saveImage(base64Image, sequence) {
  const buffer = Buffer.from(base64Image, "base64");
  const extension = detectExtension(buffer);
  const filename = `${sanitizeBasename(outputBasename)}-${String(sequence).padStart(2, "0")}.${extension}`;
  const destination = path.join(outputDir, filename);
  await mkdir(outputDir, { recursive: true });
  await writeFile(destination, buffer);
  return destination;
}

async function handleParsedEvent(parsed, savedPathsState) {
  if (!parsed) {
    return;
  }

  const { eventName, payload } = parsed;
  if (eventName) {
    console.log(`event: ${eventName}`);
  }

  if (eventName === "response.failed" || payload.type === "response.failed") {
    savedPathsState.failurePayload = payload;
  }

  if (
    eventName === "response.output_item.done" ||
    payload.type === "response.output_item.done"
  ) {
    const imageBase64 = collectImageBase64(payload);
    if (imageBase64) {
      savedPathsState.imageCount += 1;
      const savedPath = await saveImage(imageBase64, savedPathsState.imageCount);
      savedPathsState.savedPaths.push(savedPath);
      console.log(`saved: ${savedPath}`);
    }
  }
}

async function main() {
  const response = await fetch(endpoint, {
    method: "POST",
    headers: {
      "content-type": "application/json",
      accept: "text/event-stream, application/json",
      authorization: `Bearer ${authToken}`,
    },
    body: JSON.stringify(body),
  });

  if (!response.ok) {
    const errorText = await response.text();
    throw new Error(`HTTP ${response.status} ${response.statusText}\n${errorText}`);
  }

  if (!response.body) {
    throw new Error("Response body is empty.");
  }

  const contentType = response.headers.get("content-type") || "";
  if (!contentType.includes("text/event-stream")) {
    const nonStreamBody = await response.text();
    throw new Error(
      `Expected text/event-stream but received ${contentType || "unknown"}\n${nonStreamBody}`,
    );
  }

  const reader = response.body.getReader();
  const decoder = new TextDecoder();
  let pending = "";
  const savedPathsState = {
    imageCount: 0,
    savedPaths: [],
    failurePayload: null,
  };

  while (true) {
    const { value, done } = await reader.read();
    if (done) {
      break;
    }

    pending += decoder.decode(value, { stream: true });

    while (true) {
      const { rawEvent, rest } = takeNextSseEvent(pending);
      if (rawEvent === null) {
        break;
      }

      pending = rest;
      await handleParsedEvent(parseSseEvent(rawEvent), savedPathsState);
    }
  }

  pending += decoder.decode();
  while (true) {
    const { rawEvent, rest } = takeNextSseEvent(pending);
    if (rawEvent === null) {
      break;
    }

    pending = rest;
    await handleParsedEvent(parseSseEvent(rawEvent), savedPathsState);
  }

  if (pending.trim()) {
    await handleParsedEvent(parseSseEvent(pending.trim()), savedPathsState);
  }

  if (!savedPathsState.savedPaths.length) {
    if (savedPathsState.failurePayload) {
      throw new Error(
        `Generation failed: ${JSON.stringify(savedPathsState.failurePayload, null, 2)}`,
      );
    }

    throw new Error("Stream completed but no image_generation_call result was found.");
  }

  console.log(`done: ${savedPathsState.savedPaths.join(", ")}`);
}

main().catch((error) => {
  console.error(error.message || error);
  process.exitCode = 1;
});
