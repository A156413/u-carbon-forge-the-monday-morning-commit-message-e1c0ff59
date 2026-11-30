#!/usr/bin/env python3
"""The Monday Morning Commit Message -- make.fun entry.

Writes a single funny git commit message explaining why production
broke on Monday morning (104 characters, within the 200-character
gate) to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR). Deterministic:
no network, no randomness, no clock.
"""
import os

ENTRY_TEXT = "hotfix: Monday's outage was the health check passing all weekend because the checker was checking itself"
# Why this line: it reads exactly like a real commit message, and the
# joke is a sharp reversal -- the monitor that was supposed to catch
# the outage was only ever monitoring itself, so it reported green
# all weekend while prod was already down. Plausible (a self-checking
# health check is a real failure mode), quick to read in one glance,
# and fresher than the usual Friday-deploy excuse.


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)
    os.chmod(path, 0o644)
    print(ENTRY_TEXT)


if __name__ == "__main__":
    main()
