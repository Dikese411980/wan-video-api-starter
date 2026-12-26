#!/usr/bin/env bash
set -euo pipefail

# Wan 2.2 image-to-video (480p/720p, 5s or 8s; prompt, image_url & duration_seconds required)
# Usage: bash curl/wan_2_2_i2v.sh https://example.com/frame.png
: "${HOTAPI_API_KEY:?Export HOTAPI_API_KEY=hk_live_... first}"
IMAGE_URL="${1:?Usage: bash curl/wan_2_2_i2v.sh <https_image_url>}"

IDEMPOTENCY_KEY="${JOB_ID:-wan22-i2v-$(date +%s)}"
RESPONSE="$(curl -sS -X POST "https://api.hotapi.ai/v1/wan-2.2-spicy" \
  -H "Authorization: Bearer ${HOTAPI_API_KEY}" \
  -H "Content-Type: application/json" \
  -H "Idempotency-Key: ${IDEMPOTENCY_KEY}" \
  -d "$(jq -n --arg img "${IMAGE_URL}" '{
    prompt: "Gentle breeze swaying through the scene with smooth cinematic camera drift",
    image_url: $img,
    duration_seconds: 5,
    resolution: "480p"
  }')")"

echo "${RESPONSE}" | jq .
TASK_ID="$(echo "${RESPONSE}" | jq -r '.id // empty')"
echo "Poll with: curl -sS -H \"Authorization: Bearer \$HOTAPI_API_KEY\" https://api.hotapi.ai/v1/tasks/${TASK_ID} | jq ."
