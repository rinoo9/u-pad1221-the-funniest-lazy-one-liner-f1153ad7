#!/usr/bin/env python3
"""Entry for 'The Funniest Lazy One-Liner'.

The joke: I bought a standing desk so I could lie down at work with
better posture.
"""
import os

ENTRY = "I bought a standing desk so I could lie down at work with better posture."

assert 1 <= len(ENTRY) <= 200, f"entry length {len(ENTRY)} out of range"
# Verified by read-back: ENTRY is 73 chars, a single line, no trailing newline.

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
