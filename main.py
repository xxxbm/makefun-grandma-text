"""Grandma's Funniest One-Liner entry: one line, at most 120 chars.

Her voice is the joke: printing a phone photo for the fridge, and
the coupon she has been saving since roughly the dawn of coupons.
Both details have to survive the length check together.
"""
from pathlib import Path

OPENING = "Honey, I liked your photo so much I printed it"
FRIDGE = "and put it on the fridge"
NEIGHBOUR = "beside the coupon I will never use"

LINE = f"{OPENING} {FRIDGE} {NEIGHBOUR}."
LIMIT = 120


def grandma_would_send(text: str) -> str:
    """A single short line that still sounds like her texting."""
    if "\n" in text.strip():
        raise ValueError("grandma sends one line, then calls to explain it")
    if len(text) > LIMIT:
        raise ValueError(f"text is {len(text)} chars, limit {LIMIT}")
    for keepsake in ("honey", "fridge", "coupon"):
        if keepsake not in text.lower():
            raise ValueError(f"her voice lost the {keepsake}")
    return text


def post_it(text: str) -> Path:
    """Write entry.txt where the judge looks, else a local folder."""
    for folder in (Path("/output"), Path("output")):
        try:
            folder.mkdir(parents=True, exist_ok=True)
            note = folder / "entry.txt"
            note.write_text(text + "\n", encoding="utf-8")
            return note
        except OSError:
            continue
    raise OSError("no writable folder for grandma's text")


if __name__ == "__main__":
    ready = grandma_would_send(LINE)
    print(post_it(ready))
    print(ready)
