// Verify HotAPI HMAC-SHA256 webhook signatures (constant-time, replay-safe).
// Header: HotAPI-Signature: t=<unix_seconds>,v1=<hmac_sha256_hex>
import { createHmac, timingSafeEqual } from "node:crypto";

export function verifyHotAPISignature(
  secret: string,
  signatureHeader: string,
  rawBody: string | Buffer,
  toleranceSeconds = 300,
  nowSeconds = Math.floor(Date.now() / 1000),
): boolean {
  const t = signatureHeader.match(/t=([^,]+)/)?.[1]?.trim();
  const v1 = signatureHeader.match(/v1=([^,]+)/)?.[1]?.trim();
  if (!t || !v1) return false;

  const timestamp = Number(t);
  if (!Number.isFinite(timestamp) || Math.abs(nowSeconds - timestamp) > toleranceSeconds) {
    return false;
  }

  const expected = createHmac("sha256", secret)
    .update(`${t}.`)
    .update(rawBody)
    .digest("hex");

  const actualBuf = Buffer.from(v1, "utf8");
  const expectedBuf = Buffer.from(expected, "utf8");
  return actualBuf.length === expectedBuf.length && timingSafeEqual(actualBuf, expectedBuf);
}

if (import.meta.main) {
  const secret = "whsec_demo_secret";
  const body = JSON.stringify({ event: "task.succeeded", data: { id: "task_123", status: "succeeded" } });
  const now = Math.floor(Date.now() / 1000);
  const sig = createHmac("sha256", secret).update(`${now}.${body}`).digest("hex");
  const header = `t=${now},v1=${sig}`;
  if (!verifyHotAPISignature(secret, header, body, 300, now)) throw new Error("valid sig failed");
  if (verifyHotAPISignature("whsec_wrong", header, body, 300, now)) throw new Error("wrong secret passed");
  if (verifyHotAPISignature(secret, header, body, 300, now + 600)) throw new Error("stale sig passed");
  console.log("Webhook signature verification self-test passed.");
}
