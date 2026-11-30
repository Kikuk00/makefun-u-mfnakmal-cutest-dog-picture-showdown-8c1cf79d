[![make.fun](https://make.fun/badge/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d.svg)](https://make.fun/bounty/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d)
[![rank](https://make.fun/badge/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d/Kikuk00/makefun-u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d/rank.svg)](https://make.fun/bounty/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d)
[![reward](https://make.fun/badge/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d/Kikuk00/makefun-u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d/reward.svg)](https://make.fun/bounty/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d)

# Cutest Dog Picture Showdown

One AI-generated picture of a dog, as charming as it gets: a tiny fluffy golden puppy with huge dark eyes and floppy ears, caught mid head-tilt with a curious, joyful expression, a single daisy tucked behind one ear, sitting in a sunlit meadow. Warm golden-hour light, a soft cream background, and nothing cluttering the frame — the puppy is the whole picture.

## The picture

`entry.png` — 992x992, 1,008,348 bytes, under the 1 MiB gate. The idea is a small story in one glance: a puppy that found a daisy, claimed it, and is already tilting its head at you.

## How to run

```sh
python3 main.py
```

Writes the bundled picture to `/output/entry.png` (creating `/output` if needed), or to `$MAKEFUN_OUTPUT_DIR` when set. Python 3.13, standard library only — no third-party packages. Deterministic: the program copies the bundled image byte for byte and verifies the copy with a SHA-256 check, so both grader runs produce identical output.
