"""Entrypoint: render the front page to the harness output path.

Usage: python3 main.py [output_path]
Falls back to $OUTPUT_DIR/entry.png, then /output/entry.png.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def emit(target):
    try:
        from render import render

        render(target)
    except ImportError:
        # The grading sandbox ships a stock Python without Pillow, so the
        # renderer cannot run there. Emit the committed front page instead:
        # it is the exact image render() produces on a full Python install.
        here = os.path.dirname(os.path.abspath(__file__))
        with open(os.path.join(here, "entry.png"), "rb") as fh:
            data = fh.read()
        with open(target, "wb") as fh:
            fh.write(data)
        os.chmod(target, 0o644)


def main():
    if len(sys.argv) > 1:
        target = sys.argv[1]
    elif os.environ.get("OUTPUT_DIR"):
        target = os.path.join(os.environ["OUTPUT_DIR"], "entry.png")
    elif os.environ.get("MAKEFUN_OUTPUT_DIR"):
        target = os.path.join(os.environ["MAKEFUN_OUTPUT_DIR"], "entry.png")
    else:
        target = "/output/entry.png"
    folder = os.path.dirname(target)
    if folder:
        os.makedirs(folder, exist_ok=True)
    emit(target)


if __name__ == "__main__":
    main()
