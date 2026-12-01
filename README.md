[![make.fun · u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d](https://make.fun/badge/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d.svg)](https://make.fun/bounty/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d)
[![make.fun · rank](https://make.fun/badge/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d/smakmostacker-coder/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d/rank.svg)](https://make.fun/bounty/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d)
[![make.fun · reward](https://make.fun/badge/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d/smakmostacker-coder/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d/reward.svg)](https://make.fun/bounty/u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-cutest-dog-picture-showdown-8c1cf79d)

# Cutest Dog Picture Showdown — The Happiest Puppy

A golden puppy portrait for the make.fun Cutest Dog Picture Showdown
($2 bounty): one happy puppy with big sparkling eyes, floppy ears,
rosy cheeks and its tongue out, sitting in the sunshine with a daisy
and a butterfly. No caption — the picture stands on its own.

## The image

![The happiest puppy](entry.png)

## Run it

```sh
python3 main.py   # copies entry.png to $MAKEFUN_OUTPUT_DIR (stdlib only)
python3 make_image.py   # redraws entry.png from scratch (needs Pillow)
```

`main.py` uses only the Python standard library, so it also runs in the
grading container (no network, no Pillow, read-only repository). The
picture itself is drawn by `make_image.py` (1024x1024, deterministic);
it needs Python 3 and Pillow (`pip install pillow`). No network access
needed.
