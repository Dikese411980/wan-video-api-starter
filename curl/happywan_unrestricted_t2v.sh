#!/usr/bin/env bash
set -euo pipefail

# HappyWan Unrestricted text-to-video (480p/720p/1080p, 2-15s; duration_seconds & resolution required)
: "${HOTAPI_API_KEY:?Export HOTAPI_API_KEY=hk_live_... first}"

IDEMPOTENCY_KEY="${JOB_ID:-happywan-t2v-$(date +%s)}"
RESPONSE="$(curl -sS -X POST "https://api.hotapi.ai/v1/happywan-unrestricted-spicy/text-to-video" \
  -H "Authorization: Bearer ${HOTAPI_API_KEY}" \
  -H "Content-Type: application/json" \
  -H "Idempotency-Key: ${IDEMPOTENCY_KEY}" \
  -d '{
    "prompt": "Warm sunset reflection rippling across calm harbor water, gentle handheld pan",
    "duration_seconds": 5,
    "resolution": "720p",
    "ratio": "16:9",
    "generate_audio": true,
    "output_format": "mp4"
  }')"

echo "${RESPONSE}" | jq .
TASK_ID="$(echo "${RESPONSE}" | jq -r '.id // empty')"
echo "Poll with: curl -sS -H \"Authorization: Bearer \$HOTAPI_API_KEY\" https://api.hotapi.ai/v1/tasks/${TASK_ID} | jq ."
