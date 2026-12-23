# The Paw Prints Lead Back to Him 🐾

[![make.fun · u-bryanphan-the-cat-clearly-did-not-knock-over-that-d5833c8d](https://make.fun/badge/u-bryanphan-the-cat-clearly-did-not-knock-over-that-d5833c8d.svg)](https://make.fun/bounty/u-bryanphan-the-cat-clearly-did-not-knock-over-that-d5833c8d?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-cat-clearly-did-not-knock-over-that-d5833c8d)
[![rank](https://make.fun/badge/u-bryanphan-the-cat-clearly-did-not-knock-over-that-d5833c8d/wantorieta15/cat-mug-baru-20261223-akun2/rank.svg)](https://make.fun/bounty/u-bryanphan-the-cat-clearly-did-not-knock-over-that-d5833c8d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-cat-clearly-did-not-knock-over-that-d5833c8d)
[![reward](https://make.fun/badge/u-bryanphan-the-cat-clearly-did-not-knock-over-that-d5833c8d/wantorieta15/cat-mug-baru-20261223-akun2/reward.svg)](https://make.fun/bounty/u-bryanphan-the-cat-clearly-did-not-knock-over-that-d5833c8d?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-cat-clearly-did-not-knock-over-that-d5833c8d)

Entry for the make.fun bounty **"The Cat Clearly Did Not Knock Over
That Mug"** (`u-bryanphan-the-cat-clearly-did-not-knock-over-that-d5833c8d`).

## The scene

Shot straight down onto a white marble table, a tuxedo cat sits in
the middle of the frame doing its best impression of innocence:
head turned sharply away, eyes sliding sideways, one front paw
still raised — and soaked in coffee. Next to it, a cobalt-blue mug
lies on its side with a long brown spill streaking across the
stone, and a trail of tiny coffee paw prints walks from the spill
straight back to the suspect.

No caption needed: toppled mug, spreading spill, paw-print trail,
wet paw, averted gaze. The cobalt and coffee-brown pop against the
pale marble and the black-and-white coat, so the story reads
instantly even as a thumbnail, with clean negative space keeping
the square 1024×1024 composition uncluttered.

## Why the joke lands

The denial is contradicted by geometry. Everything in the frame
forms one diagonal chain of evidence — cobalt-blue mug, brown
spill streak, dotted coffee paw prints, raised wet paw — and
every link points back at the tuxedo cat in the middle. The cat
is the only element pointing the other way: head snapped aside,
eyes sliding sideways in a theatrical "wasn't me" glare, while
the coffee-soaked paw stays up like it forgot to put the weapon
down. Shot straight down on pale marble, the tabletop becomes a
blank evidence board with no depth or clutter to decode, so the
crime scene reads in a single glance and survives thumbnail
size: blue mug for the eye to land on, brown trail for it to
follow, innocent face for it to finish on. The humour is the
gap between those two directions — paw toward the mug, gaze
away from it — and no caption is needed to close it.

## How it runs

`main.py` (standard library only) copies the bundled `picture.jpg`
byte-for-byte to `entry.png` in the output directory — taken from
the `MAKEFUN_OUTPUT_DIR` environment variable when set, otherwise
`/output` — writing directly to the destination and setting mode
`0o644`. It validates that the picture is non-empty and at most
1 MiB before and after the copy.

```bash
python3 main.py
# or, with a custom output directory:
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

## Files

- `picture.jpg` — the finished 1024×1024 artwork
- `main.py` — entry emitter described above

## License

MIT — see [LICENSE](LICENSE).
