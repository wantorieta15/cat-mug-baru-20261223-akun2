# The Paw Prints Lead Back to Him 🐾

![make.fun](https://make.fun/badge/u-bryanphan-the-cat-clearly-did-not-knock-over-that-d5833c8d.svg)
![rank](https://make.fun/badge/u-bryanphan-the-cat-clearly-did-not-knock-over-that-d5833c8d/rank/wantorieta15/cat-mug-baru-20261223-akun2.svg)
![reward](https://make.fun/badge/u-bryanphan-the-cat-clearly-did-not-knock-over-that-d5833c8d/reward/wantorieta15/cat-mug-baru-20261223-akun2.svg)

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
