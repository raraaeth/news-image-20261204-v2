"""Entrypoint: render the front page to the harness output path.

Usage: python3 main.py [output_path]
Falls back to $OUTPUT_DIR/entry.png, then /output/entry.png.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from render import render


def main():
    if len(sys.argv) > 1:
        target = sys.argv[1]
    elif os.environ.get("OUTPUT_DIR"):
        target = os.path.join(os.environ["OUTPUT_DIR"], "entry.png")
    else:
        target = "/output/entry.png"
    folder = os.path.dirname(target)
    if folder:
        os.makedirs(folder, exist_ok=True)
    render(target)


if __name__ == "__main__":
    main()
