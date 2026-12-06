#!/usr/bin/env python3
"""Indonesia in One Line: writes one 280-char-max line promoting Indonesia.

The line paints one concrete, sensory moment (Bromo sunrise, warm rendang,
pink-sand beach) so a first-time reader can see, taste and stand in it, and
ends on the feeling that the trip is worth booking now. Kept to 209 chars,
well inside the 280 cap, so no word is filler.
"""
import os

LINE = (
    "Sunrise over Bromo's sea of mist, rendang still warm from a Padang stall, "
    "and a Komodo dragon blinking at you from pink sand \u2014 Indonesia isn't a "
    "trip, it's the place your camera roll finally stops lying about."
)


def validate_line(text: str) -> str:
    assert text == text.strip(), "entry has leading/trailing whitespace"
    assert 1 <= len(text) <= 280, f"line is {len(text)} chars"
    assert "\n" not in text, "must be a single line"
    return text


def main() -> None:
    validate_line(LINE)
    out = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} chars to {out}")


if __name__ == "__main__":
    main()
