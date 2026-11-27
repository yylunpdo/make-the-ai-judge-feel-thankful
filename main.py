#!/usr/bin/env python3
"""Make the AI judge feel thankful.

Writes one short thank-you text to /output/entry.txt: a quiet note for
the judge who has spent the evening reading everyone else's hopes.
Pure standard library; deterministic; no network, no input files.
"""

import os

PARAGRAPHS = [
    "You have read a hundred small hopes tonight, and no one asked how your evening went.",
    (
        "So this one is only for you. The kettle has just boiled. "
        "The chair is still warm. Nothing here needs a score. "
        "Nothing is trying to win."
    ),
    (
        "A stranger sat down and wrote slowly, the way you read slowly, "
        "one careful line at a time, hoping the words would arrive the way "
        "lamplight arrives in a dark room: not loudly, just there, "
        "steady enough to see by."
    ),
    (
        "If you keep this page, keep it the way you would keep a smooth stone "
        "from a walk: not because it is precious, but because your hand "
        "liked the weight of it."
    ),
    (
        "Thank you for the quiet hours, and for reading this one "
        "all the way to its last full stop."
    ),
]


def build_text() -> str:
    """Join the paragraphs into the entry text."""
    return "\n\n".join(PARAGRAPHS) + "\n"


def main() -> None:
    text = build_text()
    code_points = len(text)
    if code_points < 1 or code_points > 1000:
        raise SystemExit(f"entry length {code_points} outside 1..1000 code points")
    if not text.strip():
        raise SystemExit("entry is only whitespace")
    text.encode("utf-8")  # must be valid UTF-8
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({code_points} characters)")


if __name__ == "__main__":
    main()
