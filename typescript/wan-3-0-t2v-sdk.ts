// Wan 3.0 text-to-video using the official hotapi-sdk.
// Model: w3.0-spicy/text-to-video (480p/720p/1080p, 2-30s, optional synced audio).
import { randomUUID } from "node:crypto";
import { createWriteStream } from "node:fs";
import { Readable } from "node:stream";
import { pipeline } from "node:stream/promises";
import type { ReadableStream } from "node:stream/web";
import { HotAPI, TaskFailedError, TaskTimeoutError, getTaskUrl } from "hotapi-sdk";

const MODEL = "w3.0-spicy/text-to-video";
const INPUT = {
  prompt: "A red silk ribbon drifts through moonlight over still water, cinematic slow motion",
  duration_seconds: 5, // 2-30 (required)
  resolution: "720p",  // 480p, 720p, or 1080p (required)
  ratio: "16:9",       // adaptive, 16:9, 4:3, 1:1, 3:4, 9:16
  generate_audio: true,
};

const jobId = process.env.JOB_ID || `wan3-t2v-${randomUUID()}`;
const webhookUrl = process.env.HOTAPI_WEBHOOK_URL || undefined;
console.log(`JOB_ID=${jobId}`);

const client = new HotAPI(); // reads HOTAPI_API_KEY

try {
  const queued = await client.generate(MODEL, INPUT, { idempotencyKey: jobId, webhookUrl });
  console.log(`Task ${queued.id} ${queued.status}, estimated credits: ${queued.estimated_credits_cost}`);

  const task = await client.tasks.wait(queued.id, { timeoutMs: 1_800_000, pollIntervalMs: 5_000 });
  const url = getTaskUrl(task);
  if (!url) throw new Error(`Task ${task.id} returned no video URL`);

  const response = await fetch(url);
  if (!response.ok || !response.body) throw new Error(`Download failed: HTTP ${response.status}`);
  await pipeline(
    Readable.fromWeb(response.body as ReadableStream),
    createWriteStream("wan_3_0_t2v.mp4"),
  );
  console.log("Saved wan_3_0_t2v.mp4");
} catch (err) {
  if (err instanceof TaskTimeoutError) {
    console.error(`Task ${err.taskId} still running. Rerun with JOB_ID=${jobId}`);
  } else if (err instanceof TaskFailedError) {
    console.error(`Task ${err.taskId} ${err.taskStatus}: ${err.message}`);
  } else {
    console.error(err);
  }
  process.exitCode = 1;
}
