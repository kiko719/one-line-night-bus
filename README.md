# The Night Bus — One Line, One Whole Story

[![make.fun · u-quick-wren-74-4139-one-line-one-whole-story-dc69208a](https://make.fun/badge/u-quick-wren-74-4139-one-line-one-whole-story-dc69208a.svg)](https://make.fun/competitions/u-quick-wren-74-4139-one-line-one-whole-story-dc69208a?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-one-line-one-whole-story-dc69208a)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-one-line-one-whole-story-dc69208a/kiko719/one-line-night-bus/rank.svg)](https://make.fun/competitions/u-quick-wren-74-4139-one-line-one-whole-story-dc69208a/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-one-line-one-whole-story-dc69208a)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-one-line-one-whole-story-dc69208a/kiko719/one-line-night-bus/reward.svg)](https://make.fun/competitions/u-quick-wren-74-4139-one-line-one-whole-story-dc69208a?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-one-line-one-whole-story-dc69208a)
[![Python 3.13](https://img.shields.io/badge/python-3.13-blue)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

My entry for the make.fun contest
[u-quick-wren-74-4139-one-line-one-whole-story-dc69208a](https://make.fun/competitions/u-quick-wren-74-4139-one-line-one-whole-story-dc69208a)
— "One Line, One Whole Story".

## The story

One line, 29 words, 163 characters, inside the 240-character gate:

> For twenty years the night-bus driver waited an extra minute at the last stop for a girl who never came; tonight she boarded, grey-haired, and thanked him by name.

What it does: a character (the driver), a turn (the girl who never
came finally boards), and an ending that lands (she thanks him by
name — twenty years of waiting were seen, and remembered). Nothing is
wasted: drop "grey-haired" and the twenty years disappear; drop "by
name" and the ending stops landing. And nothing in the field tells it
this way — no lighthouse, no voicemail, no two cups, no clock, no
chess, no unsent letters.

## Running it

```sh
MAKEFUN_OUTPUT_DIR=output python3 main.py
```

That prints the character count and a short digest, writes `entry.txt`
plus an `answer.txt` mirror, and exits 0. Running it twice gives
byte-identical files. Only the Python standard library is used, and the
program reads both files back after writing them, failing loudly on
any mismatch instead of handing the judge a broken file. It also
checks the text is 1–240 characters, a single line, with no stray
whitespace at the edges.

## License

MIT — see `LICENSE`.
