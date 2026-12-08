#!/usr/bin/env python3
"""One Sentence That Fixes Coding Agents — make.fun entry.

Writes a single system-prompt line (under 200 characters) targeting a real
coding-agent failure mode: claiming work done without a verification loop.
Pure standard library, no network, deterministic output.
Output: 156 characters, under the 200-character cap.
"""

import os

LINE = (
    "Before claiming a task done, run the project's own tests and paste "
    "the failing output first; if you cannot reproduce the failure, say so "
    "and change nothing."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
