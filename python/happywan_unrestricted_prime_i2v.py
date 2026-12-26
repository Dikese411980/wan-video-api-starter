"""HappyWan Unrestricted Prime image-to-video (480p/720p/1080p/4k, 2-15s).

Usage: python happywan_unrestricted_prime_i2v.py <image_path_or_https_url>
"""

from __future__ import annotations

import os
import sys
import uuid
from pathlib import Path

import httpx
from hotapi import HotAPI, HotAPIError, TaskFailedError, TaskTimeoutError

MODEL = "happywan-unrestricted-prime-spicy/image-to-video"


def main() -> None:
    if len(sys.argv) != 2:
        sys.exit("Usage: python happywan_unrestricted_prime_i2v.py <image_path_or_https_url>")

    source = sys.argv[1]
    job_id = os.environ.get("JOB_ID") or f"happywan-prime-i2v-{uuid.uuid4()}"
    webhook_url = os.environ.get("HOTAPI_WEBHOOK_URL") or None
    print(f"JOB_ID={job_id}")

    with HotAPI() as client:  # reads HOTAPI_API_KEY
        try:
            image_url = source if source.startswith("https://") else client.uploads.create(source).url
            payload = {
                "image_url": image_url,
                "prompt": "Smooth slow dolly forward as soft ambient light shifts across the scene",
                "duration_seconds": 5,  # 2-15 (required)
                "resolution": "720p",   # 480p, 720p, 1080p, or 4k (required)
                "ratio": "adaptive",
                "generate_audio": True,
                "output_format": "mp4",
            }
            task = client.generate(MODEL, payload, idempotency_key=job_id, webhook_url=webhook_url)
            print(f"Task {task.id} {task.status}, estimated credits: {task.estimated_credits_cost}")
            task = client.tasks.wait(task.id, timeout=1800, poll_interval=5)
        except TaskTimeoutError as err:
            sys.exit(f"Task {err.task_id} still running. Rerun with JOB_ID={job_id}")
        except TaskFailedError as err:
            sys.exit(f"Task {err.task.id} {err.task_status}: {err.message}")
        except HotAPIError as err:
            sys.exit(f"{type(err).__name__}: {err.message} (request_id={err.request_id})")

    if not task.url:
        sys.exit(f"Task {task.id} returned no video URL")

    output = Path("happywan_unrestricted_prime_i2v.mp4")
    with httpx.stream("GET", task.url, follow_redirects=True, timeout=120) as response:
        response.raise_for_status()
        with output.open("wb") as file:
            for chunk in response.iter_bytes():
                file.write(chunk)
    print(f"Saved {output}")


if __name__ == "__main__":
    main()
