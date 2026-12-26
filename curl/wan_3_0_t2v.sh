#!/usr/bin/env bash
set -euo pipefail

# Wan 3.0 text-to-video (480p/720p/1080p, 2-30s; duration_seconds & resolution required)
: "${HOTAPI_API_KEY:?Export HOTAPI_API_KEY=hk_live_... first}"

IDEMPOTENCY_KEY="${JOB_ID:-wan3-t2v-$(date +%s)}"
RESPONSE="$(curl -sS -X POST "https://api.hotapi.ai/v1/w3.0-spicy/text-to-video" \
  -H "Authorization: Bearer ${HOTAPI_API_KEY}" \
  -H "Content-Type: application/json" \
  -H "Idempotency-Key: ${IDEMPOTENCY_KEY}" \
  -d '{
    "prompt": "A red silk ribbon drifts through moonlight over still water, cinematic slow motion",
    "duration_seconds": 5,
    "resolution": "720p",
    "ratio": "16:9",
    "generate_audio": true
  }')"

echo "${RESPONSE}" | jq .
TASK_ID="$(echo "${RESPONSE}" | jq -r '.id // empty')"
echo "Poll with: curl -sS -H \"Authorization: Bearer \$HOTAPI_API_KEY\" https://api.hotapi.ai/v1/tasks/${TASK_ID} | jq ."
