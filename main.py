"""The 3 A.M. Outage Status Page: One Calm Line.

Service is paused, data is safe, engineers are on it.
"""

import os

ENTRY = "Service is paused, data is safe, engineers are on it — next update in 15 minutes, sooner if fixed."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
