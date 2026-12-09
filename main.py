"""One-line entry: a whole tiny story in one line (make.fun).

Writes a single 163-character story line to
$MAKEFUN_OUTPUT_DIR/entry.txt (and a mirror copy, answer.txt),
then verifies the written file byte-for-byte.
Stdlib only, deterministic.
"""

import hashlib
import os
import sys

LINE = (
    "For twenty years the night-bus driver waited an extra minute at the "
    "last stop for a girl who never came; tonight she boarded, grey-haired, "
    "and thanked him by name."
)


def write_text(path: str, text: str) -> None:
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def read_text(path: str) -> str:
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is empty", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)

    entry_path = os.path.join(out_dir, "entry.txt")
    answer_path = os.path.join(out_dir, "answer.txt")

    text = LINE + "\n"
    write_text(entry_path, text)
    write_text(answer_path, text)

    read_back = read_text(entry_path)
    mirror_back = read_text(answer_path)

    assert read_back == text, "entry.txt does not match LINE"
    assert mirror_back == text, "answer.txt does not match LINE"
    assert 1 <= len(LINE) <= 240, "LINE outside 1-240 chars"
    assert "\n" not in LINE, "LINE contains a newline"
    assert LINE.strip() == LINE, "LINE has leading/trailing whitespace"
    assert read_back.count("\n") == 1, "entry.txt must be exactly one line"

    digest = hashlib.sha256(LINE.encode("utf-8")).hexdigest()[:16]
    print("chars:", len(LINE))
    print("bytes:", len(LINE.encode("utf-8")))
    print("words:", len(LINE.split()))
    print("sha256[:16]:", digest)
    print("entry.txt:", entry_path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
