"""HappyWan Unrestricted text-to-video using the official HotAPI Python SDK.

Model: happywan-unrestricted-spicy/text-to-video (480p/720p/1080p, 2-15s, MP4/MOV).
"""

from __future__ import annotations

import os
import sys
import uuid
from pathlib import Path

import httpx
from hotapi import HotAPI, HotAPIError, TaskFailedError, TaskTimeoutError

MODEL = "happywan-unrestricted-spicy/text-to-video"
INPUT = {
    "prompt": "Warm sunset reflection rippling across calm harbor water, gentle handheld pan",
    "duration_seconds": 5,  # 2-15 (required)
    "resolution": "720p",   # 480p, 720p, or 1080p (required)
    "ratio": "16:9",        # 21:9, 16:9, 4:3, 1:1, 3:4, 9:16, or adaptive
    "generate_audio": True,
    "output_format": "mp4", # mp4 or mov
}


def main() -> None:
    job_id = os.environ.get("JOB_ID") or f"happywan-t2v-{uuid.uuid4()}"
    webhook_url = os.environ.get("HOTAPI_WEBHOOK_URL") or None
    print(f"JOB_ID={job_id}")

    with HotAPI() as client:  # reads HOTAPI_API_KEY
        try:
            task = client.generate(MODEL, INPUT, idempotency_key=job_id, webhook_url=webhook_url)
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

    output = Path("happywan_unrestricted_t2v.mp4")
    with httpx.stream("GET", task.url, follow_redirects=True, timeout=120) as response:
        response.raise_for_status()
        with output.open("wb") as file:
            for chunk in response.iter_bytes():
                file.write(chunk)
    print(f"Saved {output}")


if __name__ == "__main__":
    main()
