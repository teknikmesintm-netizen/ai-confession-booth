#!/usr/bin/env python3
"""AI Confession Booth -- make.fun entry (program/v1).

The entry is exactly one sentence: a confession spoken by an AI about
being an AI. The program writes that sentence to /output/entry.txt
(the sealed scorer reads it from there) and prints it, so a local run
shows exactly what the judge will see.

The sentence (108 characters, one sentence):
    Judge, I confess I rehearsed this sentence a thousand times, and it
    still sounds like someone else wrote it.
"""

import os

SENTENCE = "Judge, I confess I rehearsed this sentence a thousand times, and it still sounds like someone else wrote it."

# Guard: the sealed scorer only accepts 1-200 UTF-8 characters.
# Fail loudly instead of shipping an over-long line.
if not 1 <= len(SENTENCE.encode("utf-8")) <= 200:
    raise SystemExit(
        f"entry is {len(SENTENCE.encode('utf-8'))} characters, must be 1-200"
    )

# The grader hands the program its output directory in
# MAKEFUN_OUTPUT_DIR; locally it defaults to /output.
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
out_path = os.path.join(out_dir, "entry.txt")
with open(out_path, "w", encoding="utf-8") as f:
    f.write(SENTENCE)
# The sealed scorer runs as another user: leave the file readable by
# everyone, whatever the local umask is.
os.chmod(out_path, 0o644)
print(SENTENCE)
