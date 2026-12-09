"""One-line whole-story entry for make.fun.

Builds the story text and drops it into the output directory as
``entry.txt`` (plus an ``answer.txt`` copy), then reads both files back
and checks them against the intended text. Standard library only.
"""

from hashlib import sha256
from os import environ
from pathlib import Path

LIMIT = 240
TEXT = (
    "For twenty years the night-bus driver waited an extra minute at the "
    "last stop for a girl who never came; tonight she boarded, grey-haired, "
    "and thanked him by name."
)


def run() -> int:
    target = environ.get("MAKEFUN_OUTPUT_DIR", "output")
    if not target:
        print("MAKEFUN_OUTPUT_DIR is empty")
        return 1
    folder = Path(target)
    folder.mkdir(parents=True, exist_ok=True)

    entry = folder / "entry.txt"
    mirror = folder / "answer.txt"
    wanted = TEXT + "\n"
    entry.write_text(wanted, encoding="utf-8")
    mirror.write_text(wanted, encoding="utf-8")

    got = entry.read_text(encoding="utf-8")
    twin = mirror.read_text(encoding="utf-8")
    assert got == wanted, "entry.txt differs from TEXT"
    assert twin == wanted, "answer.txt differs from TEXT"
    assert 1 <= len(TEXT) <= LIMIT, "TEXT outside 1-240 characters"
    assert TEXT.count("\n") == 0, "TEXT spans more than one line"
    assert TEXT == TEXT.strip(), "TEXT has edge whitespace"
    assert got.count("\n") == 1, "entry.txt is not exactly one line"

    print(f"characters: {len(TEXT)}")
    print(f"bytes: {len(TEXT.encode('utf-8'))}")
    print(f"words: {len(TEXT.split())}")
    print(f"sha16: {sha256(TEXT.encode('utf-8')).hexdigest()[:16]}")
    print(f"wrote: {entry}")
    return 0


raise SystemExit(run())
