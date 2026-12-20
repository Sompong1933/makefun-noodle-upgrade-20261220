#!/usr/bin/env python3
"""Write one sentence naming the best instant-noodle upgrade (make.fun entry)."""

from pathlib import Path

OPENING = "Whisk a heaped spoon of crunchy peanut butter into the hot broth"
MIDDLE = "until it melts satay-silk"
ENDING = "coating each springy strand in roasted, salty-sweet richness and crunchy peanut bits"


def build_sentence() -> str:
    sentence = f"{OPENING} {MIDDLE}, {ENDING}."
    assert "\n" not in sentence
    assert 1 <= len(sentence) <= 180, len(sentence)
    return sentence


def main() -> None:
    sentence = build_sentence()
    try:
        out_dir = Path("/output")
        out_dir.mkdir(parents=True, exist_ok=True)
    except OSError:
        out_dir = Path("output")
        out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(sentence, encoding="utf-8")
    print(sentence)


if __name__ == "__main__":
    main()
