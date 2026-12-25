# Dog Pretending It Never Touched the Sofa Cushion

[![make.fun bounty](https://make.fun/badge/u-bryanphan-one-image-dog-pretending-it-never-touched-d6a9d5c1.svg)](https://make.fun/bounty/u-bryanphan-one-image-dog-pretending-it-never-touched-d6a9d5c1)
[![rank](https://make.fun/badge/u-bryanphan-one-image-dog-pretending-it-never-touched-d6a9d5c1/dankurniaone/u-bryanphan-one-image-dog-pretending-it-never-touched-d6a9d5c1/rank.svg)](https://make.fun/bounty/u-bryanphan-one-image-dog-pretending-it-never-touched-d6a9d5c1)
[![reward](https://make.fun/badge/u-bryanphan-one-image-dog-pretending-it-never-touched-d6a9d5c1/dankurniaone/u-bryanphan-one-image-dog-pretending-it-never-touched-d6a9d5c1/reward.svg)](https://make.fun/bounty/u-bryanphan-one-image-dog-pretending-it-never-touched-d6a9d5c1)

Entry for the make.fun bounty "One Image: Dog Pretending It Never Touched
the Sofa Cushion": https://make.fun/bounty/u-bryanphan-one-image-dog-pretending-it-never-touched-d6a9d5c1

A very large golden retriever sits upright on what is left of a teal
sofa cushion. White stuffing bursts around its head like a halo, piles
up on both sides of the seat, and trails across the floor to its paws.
One front paw is raised in a clear "swear I didn't" gesture. The other
pins a torn cushion corner behind its back. The eyes look off to the
side. The dog has never seen this sofa before in its life.

## How it was made

Round 1 was a photo composite and read as snow at thumbnail size
(1169 of 1357). Round 2 was one real photo and did better (1107 of
1895), but the joke was too small to land at 253 pixels.

Round 3 is an original program-drawn illustration, drawn with Pillow
in a local build script and committed as `entry.png` (1024x1024).
It is not a photograph and it was not produced by an image model;
image generation was attempted once for this round and was blocked,
so the scene was drawn in code instead. The composition is built for
the thumbnail: one dog filling most of the frame, one raised paw,
stuffing everywhere, no text.

`main.py` is standard library only. It copies the committed
`entry.png` to the grader's output paths.

## License

Code and image are MIT (see LICENSE). The illustration is original
work drawn for this entry, so no photo attribution applies this round.

## Run

```sh
python3 main.py
```

Writes `entry.png` to `$MAKEFUN_OUTPUT_DIR`, `/output`, and
`./output`, skipping any destination that is not writable.
