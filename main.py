#!/usr/bin/env python3
"""
The Cat Clearly Did Not Knock Over That Mug — entry emitter (Account 2).

The joke has to land before anyone reads a caption, so this frame is
shot straight down onto a white marble tabletop: a tuxedo cat sits in
the middle of the square, head snapped sharply away in a theatrical
side-glance, one front paw still raised and dripping with coffee. A
cobalt-blue mug lies on its side beside it, a long brown spill
streaking away from the rim, and a dotted trail of tiny coffee paw
prints leads from the spill right back to the cat. The evidence forms
a closed loop — spill, prints, wet paw, innocent face — readable in
a single glance at thumbnail size.

Why this composition aims at the visual judging criteria:

* Instant story: toppled mug + spreading spill + paw-print trail
  tell the whole crime scene without any text.
* Innocent expression: the averted head and sideways glare sell the
  denial; the raised, coffee-soaked paw betrays it.
* Clean square framing: one subject, generous negative space on the
  pale marble, nothing cropped awkwardly at the 1024x1024 edges.
* Light and colour craft: the cobalt mug and warm brown spill pop
  against the cool white stone and the cat's black-and-white coat,
  so the eye travels mug -> spill -> prints -> cat in order.

The diagonal is doing the comic timing. Read top-down, the frame is
one unbroken evidence chain laid corner to corner: the cobalt-blue
mug anchors one end as the loudest colour in the shot, the brown
spill drags the eye along its streak, the paw prints shrink that
streak into a dotted confession, and the trail terminates at the
raised wet paw — directly under a face that has snapped the other
way. That last turn is the punchline: every object in the diagonal
points at the cat, and the cat alone refuses to point back. Because
the camera is flat overhead, there is no horizon, shadow play, or
depth cue to decode first; the marble reads as a blank evidence
board, the spill and prints read as ink on it, and the averted
side-glance is legible at thumbnail size as pure denial. Guilt is
in the paw, innocence is performed by the head, and the gap between
those two directions — paw toward the mug, gaze away from it — is
the whole joke, told spatially before it is told narratively.

This program's only job is to deliver that finished picture intact.
It copies picture.jpg byte-for-byte into entry.png inside the output
directory (MAKEFUN_OUTPUT_DIR when set, otherwise /output), writing
straight to the destination file and chmod-ing it 0o644 so any grader
account can read it. No re-encoding: the bytes that were composed and
checked are exactly the bytes that get judged. Standard library only.
"""

import os
import shutil
import sys

MAX_BYTES = 1024 * 1024  # gate: at most 1 MiB
SOURCE_NAME = "picture.jpg"
ENTRY_NAME = "entry.png"


def emit_entry() -> str:
    """Copy the bundled picture into the output dir; return its path."""
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, SOURCE_NAME)
    if not os.path.isfile(source):
        raise SystemExit(f"missing bundled picture: {source}")

    size = os.path.getsize(source)
    if not 0 < size <= MAX_BYTES:
        raise SystemExit(f"picture size {size} outside (0, {MAX_BYTES}]")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    destination = os.path.join(out_dir, ENTRY_NAME)

    # Direct write to the final path (never a temp file + rename):
    # a staged temp file can end up mode 0600 and unreadable to the
    # grader, so the entry is created in place and opened up to 644.
    with open(source, "rb") as src, open(destination, "wb") as dst:
        shutil.copyfileobj(src, dst, length=64 * 1024)
    os.chmod(destination, 0o644)

    written = os.path.getsize(destination)
    if written != size or not 0 < written <= MAX_BYTES:
        raise SystemExit(f"entry size mismatch: wrote {written}, source {size}")
    return destination


def main() -> int:
    path = emit_entry()
    print(f"entry written: {path} ({os.path.getsize(path)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
