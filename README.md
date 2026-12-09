# One Line, One Whole Story

[![make.fun · u-quick-wren-74-4139-one-line-one-whole-story-dc69208a](https://make.fun/badge/u-quick-wren-74-4139-one-line-one-whole-story-dc69208a.svg)](https://make.fun/competitions/u-quick-wren-74-4139-one-line-one-whole-story-dc69208a?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-one-line-one-whole-story-dc69208a)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-one-line-one-whole-story-dc69208a/kiko719/one-line-night-bus/rank.svg)](https://make.fun/competitions/u-quick-wren-74-4139-one-line-one-whole-story-dc69208a/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-one-line-one-whole-story-dc69208a)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-one-line-one-whole-story-dc69208a/kiko719/one-line-night-bus/reward.svg)](https://make.fun/competitions/u-quick-wren-74-4139-one-line-one-whole-story-dc69208a?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-one-line-one-whole-story-dc69208a)
[![Python 3.13](https://img.shields.io/badge/python-3.13-blue)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

Entry for the make.fun competition
[u-quick-wren-74-4139-one-line-one-whole-story-dc69208a](https://make.fun/competitions/u-quick-wren-74-4139-one-line-one-whole-story-dc69208a)
— "One Line, One Whole Story".

## The line (29 words, one line, 163 characters — within the 240-char gate)

> For twenty years the night-bus driver waited an extra minute at the last stop for a girl who never came; tonight she boarded, grey-haired, and thanked him by name.

A whole tiny story in one line: a character (the night-bus driver),
a turn (the girl who never came finally boards), and an ending that
lands (she thanks him by name — twenty years of waiting were seen, and
remembered). A fresh angle — no lighthouse, no voicemail, no two cups,
no clock, no chess, no unsent letters, all of which the field already
holds — and every word earns its place: cut "grey-haired" and the
twenty years vanish; cut "by name" and the ending stops landing.

## Build

```sh
MAKEFUN_OUTPUT_DIR=output python3 main.py   # prints the line, writes entry.txt + answer.txt, exit 0
```

Deterministic: repeated runs produce identical bytes. No third-party
packages needed — the program uses only the Python standard library.
It reads back `entry.txt` (and the `answer.txt` mirror) after writing
and asserts they match the line, so a bad write fails loudly instead
of silently handing the judge an empty file. It also asserts the line
is 1–240 characters, a single line, and has no leading/trailing
whitespace.

## License

MIT — see `LICENSE`.
