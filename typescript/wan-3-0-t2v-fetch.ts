// Wan 3.0 text-to-video using raw fetch (zero SDK dependency).
// Endpoint: POST https://api.hotapi.ai/v1/w3.0-spicy/text-to-video
import { randomUUID } from "node:crypto";
import { writeFile } from "node:fs/promises";

const baseUrl = (process.env.HOTAPI_BASE_URL || "https://api.hotapi.ai").replace(/\/+$/, "");
const apiKey = process.env.HOTAPI_API_KEY;
if (!apiKey) {
  console.error("Export HOTAPI_API_KEY=hk_live_... first");
  process.exit(1);
}

const jobId = process.env.JOB_ID || `wan3-fetch-${randomUUID()}`;
const webhookUrl = process.env.HOTAPI_WEBHOOK_URL;
const qs = webhookUrl ? `?webhook=${encodeURIComponent(webhookUrl)}` : "";

const submitRes = await fetch(`${baseUrl}/v1/w3.0-spicy/text-to-video${qs}`, {
  method: "POST",
  headers: {
    Authorization: `Bearer ${apiKey}`,
    "Content-Type": "application/json",
    "Idempotency-Key": jobId,
  },
  body: JSON.stringify({
    prompt: "A red silk ribbon drifts through moonlight over still water, cinematic slow motion",
    duration_seconds: 5, // 2-30 (required)
    resolution: "720p",  // 480p, 720p, or 1080p (required)
    ratio: "16:9",
    generate_audio: true,
  }),
});
if (!submitRes.ok) throw new Error(`Submit failed (${submitRes.status}): ${await submitRes.text()}`);

let task = (await submitRes.json()) as {
  id: string;
  status: string;
  estimated_credits_cost?: number;
  output?: { assets?: Array<{ url: string }> };
  error?: unknown;
};
console.log(`JOB_ID=${jobId} task=${task.id} est_credits=${task.estimated_credits_cost ?? "?"}`);

const deadline = Date.now() + 1_800_000;
while (!["succeeded", "failed", "cancelled", "expired"].includes(task.status)) {
  if (Date.now() > deadline) throw new Error(`Timed out waiting for ${task.id}`);
  await new Promise((r) => setTimeout(r, 5_000));
  const pollRes = await fetch(`${baseUrl}/v1/tasks/${task.id}`, {
    headers: { Authorization: `Bearer ${apiKey}` },
  });
  if (!pollRes.ok) throw new Error(`Poll failed (${pollRes.status}): ${await pollRes.text()}`);
  task = (await pollRes.json()) as typeof task;
}

if (task.status !== "succeeded") {
  throw new Error(`Task ${task.id} ${task.status}: ${JSON.stringify(task.error)}`);
}

const url = task.output?.assets?.[0]?.url;
if (!url) throw new Error(`Task ${task.id} returned no video URL`);

const dl = await fetch(url);
if (!dl.ok) throw new Error(`Download failed (${dl.status})`);
await writeFile("wan_3_0_fetch.mp4", Buffer.from(await dl.arrayBuffer()));
console.log("Saved wan_3_0_fetch.mp4");
