# Dog Pretending It Never Touched the Sofa Cushion

[![make.fun bounty](https://make.fun/badge/u-bryanphan-one-image-dog-pretending-it-never-touched-d6a9d5c1.svg)](https://make.fun/competitions/u-bryanphan-one-image-dog-pretending-it-never-touched-d6a9d5c1)
[![rank](https://make.fun/badge/u-bryanphan-one-image-dog-pretending-it-never-touched-d6a9d5c1/dankurniaone/u-bryanphan-one-image-dog-pretending-it-never-touched-d6a9d5c1/rank.svg)](https://make.fun/competitions/u-bryanphan-one-image-dog-pretending-it-never-touched-d6a9d5c1)
[![reward](https://make.fun/badge/u-bryanphan-one-image-dog-pretending-it-never-touched-d6a9d5c1/dankurniaone/u-bryanphan-one-image-dog-pretending-it-never-touched-d6a9d5c1/reward.svg)](https://make.fun/competitions/u-bryanphan-one-image-dog-pretending-it-never-touched-d6a9d5c1)

Entry for the make.fun bounty "One Image: Dog Pretending It Never Touched
the Sofa Cushion". A golden retriever sits up straight in front of the
sofa, staring at the camera like nothing happened, while cushion
stuffing covers the floor, trails back to a torn cushion, and sticks to
its head and muzzle.

## How it was made

This is a composite of real, freely licensed photographs. It was not
made with an image generation model. The pieces were cut out and layered
locally with Python and Pillow, then exported as one 1024x1024 JPEG
(`entry.jpg`, 174,234 bytes). `main.py` is stdlib only and copies that
file to the grader's output path as `entry.png`. The bounty gate accepts
a whole PNG or JPEG at that path.

## Photo sources and licenses

Every photographic element comes from Wikimedia Commons:

- Dog: "Golden Retriever Reggy.jpg" by Zvezda Severa (Звезда Севера),
  public domain.
  https://commons.wikimedia.org/wiki/File:Golden_Retriever_Reggy.jpg
  Cropped and masked; the white on its muzzle and chest is from the
  original photo.
- Sofa, room, and the torn cushion fabric: "Cozy living room setting
  with a yellow sofa and a coffee table adorned with cups and a flower
  pot.jpg" by Shixart1985, CC BY 2.0.
  https://commons.wikimedia.org/wiki/File:Cozy_living_room_setting_with_a_yellow_sofa_and_a_coffee_table_adorned_with_cups_and_a_flower_pot.jpg
  The torn cushion on the right is the sofa's own pillow from the same
  photo, cut out with a jagged tear.
- Cushion stuffing texture: the cotton pile in "Cotton Carding.jpg" by
  Homa Amirian, CC BY-SA 4.0.
  https://commons.wikimedia.org/wiki/File:Cotton_Carding.jpg
  Cut into irregular puffs and piles for the exploded fluff.

Because one source is CC BY-SA 4.0, the composite image is shared under
CC BY-SA 4.0. The code in this repo is MIT (see LICENSE).

## Run

```sh
python3 main.py
```

Writes `entry.png` to `$MAKEFUN_OUTPUT_DIR`, `/output`, and
`./output`, skipping any destination that is not writable.
