#!/usr/bin/env python3
"""Standup Alibi Sprint — one hilarious sentence explaining why I missed
the morning standup. Writes the alibi to /output/entry.txt."""

import os

ALIBI = (
    "My cat knocked my phone into the dog's water bowl at 6:12 AM, "
    "then parked himself on the charger like a tiny furry bouncer "
    "who already declined the meeting on my behalf."
)

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ALIBI)

if __name__ == "__main__":
    main()
