"""Wan 3.0 text-to-video using raw httpx (zero SDK dependency).

Endpoint: POST https://api.hotapi.ai/v1/w3.0-spicy/text-to-video
"""

from __future__ import annotations

import os
import sys
import time
import urllib.parse
import uuid
from pathlib import Path

import httpx

BASE_URL = os.environ.get("HOTAPI_BASE_URL", "https://api.hotapi.ai").rstrip("/")
MODEL = "w3.0-spicy/text-to-video"


def main() -> None:
    api_key = os.environ.get("HOTAPI_API_KEY")
    if not api_key:
        sys.exit("Export HOTAPI_API_KEY=hk_live_... first")

    job_id = os.environ.get("JOB_ID") or f"wan3-httpx-{uuid.uuid4()}"
    webhook_url = os.environ.get("HOTAPI_WEBHOOK_URL") or None
    query = f"?webhook={urllib.parse.quote(webhook_url, safe='')}" if webhook_url else ""

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
        "Idempotency-Key": job_id,
    }
    payload = {
        "prompt": "A red silk ribbon drifts through moonlight over still water, cinematic slow motion",
        "duration_seconds": 5,  # 2-30 (required)
        "resolution": "720p",   # 480p, 720p, or 1080p (required)
        "ratio": "16:9",
        "generate_audio": True,
    }

    with httpx.Client(timeout=60) as client:
        submit = client.post(f"{BASE_URL}/v1/{MODEL}{query}", headers=headers, json=payload)
        submit.raise_for_status()
        task = submit.json()
        task_id = task["id"]
        print(f"JOB_ID={job_id} task={task_id} est_credits={task.get('estimated_credits_cost')}")

        deadline = time.monotonic() + 1800
        while task.get("status") not in ("succeeded", "failed", "cancelled", "expired"):
            if time.monotonic() > deadline:
                sys.exit(f"Timed out waiting for {task_id}. Rerun with JOB_ID={job_id}")
            time.sleep(5)
            poll = client.get(f"{BASE_URL}/v1/tasks/{task_id}", headers={"Authorization": f"Bearer {api_key}"})
            poll.raise_for_status()
            task = poll.json()

        if task["status"] != "succeeded":
            sys.exit(f"Task {task_id} {task['status']}: {task.get('error')}")

        video_url = task["output"]["assets"][0]["url"]
        output = Path("wan_3_0_httpx.mp4")
        with client.stream("GET", video_url, follow_redirects=True, timeout=120) as resp:
            resp.raise_for_status()
            with output.open("wb") as file:
                for chunk in resp.iter_bytes():
                    file.write(chunk)
        print(f"Saved {output}")


if __name__ == "__main__":
    main()
