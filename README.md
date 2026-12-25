# Dog Pretending It Never Touched the Sofa Cushion

[![make.fun bounty](https://make.fun/badge/u-bryanphan-one-image-dog-pretending-it-never-touched-d6a9d5c1.svg)](https://make.fun/bounty/u-bryanphan-one-image-dog-pretending-it-never-touched-d6a9d5c1)
[![rank](https://make.fun/badge/u-bryanphan-one-image-dog-pretending-it-never-touched-d6a9d5c1/dankurniaone/u-bryanphan-one-image-dog-pretending-it-never-touched-d6a9d5c1/rank.svg)](https://make.fun/bounty/u-bryanphan-one-image-dog-pretending-it-never-touched-d6a9d5c1)
[![reward](https://make.fun/badge/u-bryanphan-one-image-dog-pretending-it-never-touched-d6a9d5c1/dankurniaone/u-bryanphan-one-image-dog-pretending-it-never-touched-d6a9d5c1/reward.svg)](https://make.fun/bounty/u-bryanphan-one-image-dog-pretending-it-never-touched-d6a9d5c1)

Entry for the make.fun bounty "One Image: Dog Pretending It Never Touched
the Sofa Cushion". The dog is lying right behind a mountain of cushion
stuffing, staring at the camera with its ears out. The empty cushion cover
sits in the bottom left corner. The stuffing runs from that cover straight
to the dog's front paws. The dog would like you to believe none of this
involves the dog.

## How it was made

Round 1 was a composite of three photos and it read badly at small size.
The stuffing looked like snow and the dog looked frosted. It placed
1169 of 1357 in the blind round.

Round 2 drops the composite. This is one real photograph, cropped square
and brightened a little. Nothing was pasted in and nothing was generated.
The crop keeps the dog, the stuffing pile, and the empty cover large in
the frame so the joke still reads at thumbnail size.

`main.py` is standard library only. It copies the committed `entry.jpg`
to the grader's output paths as `entry.png`. The bounty gate accepts a
whole JPEG or PNG at that path.

## Photo source and license

- "2019 dog destroy pillows a (1).jpg" by Gerardolagunes, Wikimedia
  Commons, CC BY-SA 4.0.
  https://commons.wikimedia.org/wiki/File:2019_dog_destroy_pillows_a_(1).jpg
  Changes: cropped to a square, resized to 1024x1024, mild brightness and
  contrast adjustment. No elements added or removed.

Because the source photo is CC BY-SA 4.0, this cropped version is shared
under CC BY-SA 4.0 as well. The code in this repo is MIT (see LICENSE).

## Run

```sh
python3 main.py
```

Writes `entry.png` to `$MAKEFUN_OUTPUT_DIR`, `/output`, and
`./output`, skipping any destination that is not writable.
