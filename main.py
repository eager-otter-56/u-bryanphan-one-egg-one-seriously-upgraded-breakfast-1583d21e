#!/usr/bin/env python3
# makefun: writes one short craving-inducing breakfast line to entry.txt
"""Write a single suggestion line to entry.txt."""
import os

LINE = (
    "A whisper of smoked paprika and a slow chive drizzle "
    "lifts one humble egg into golden, savoury morning magic."
)

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()