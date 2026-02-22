import os
import time
from pathlib import Path

WATCH_FOLDER = Path("Inbox")
seen = set(os.listdir(WATCH_FOLDER)) if WATCH_FOLDER.exists() else set()

while True:
    files = set(os.listdir(WATCH_FOLDER)) if WATCH_FOLDER.exists() else set()
    new = files - seen

    for f in new:
        print(f"New task detected: {f}")
        # Claude Code trigger ka placeholder
        # Example: read file & process task

    seen = files
    time.sleep(5)  # 5 seconds delay
