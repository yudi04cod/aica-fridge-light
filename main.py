"""Aica Fridge Light.

A make.fun entry for "u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d".

Deterministic and standard-library only: validates the entry text,
runs a strengthened self-check on its specifics (exact length, required
details in order, no tabs, closing vow intact), and writes it to
``/output/entry.txt`` (falling back to ``./output/entry.txt`` when
``/output`` is not writable, e.g. on a local run).
"""

import os
from pathlib import Path

ENTRY = "3:04 a.m.: I watched you eat your sister's tiramisu standing up, whispering 'just the corner'; at breakfast you'll blame Dad, and I'll say nothing."

OUTPUT_PATH = Path("/output/entry.txt")
MIN_LENGTH = 1
MAX_LENGTH = 160
EXPECTED_LENGTH = 147
REQUIRED = ['3:04 a.m.', 'tiramisu', 'blame Dad']


def validate(text):
    """Reject anything that is not one clean, single-spaced line."""
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if "\n" in text or "\r" in text or "\t" in text:
        raise ValueError("entry must be a single line without tabs")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "  " in text:
        raise ValueError("entry must use single spaces only")
    if not MIN_LENGTH <= len(text) <= MAX_LENGTH:
        raise ValueError(
            f"entry must be {MIN_LENGTH}-{MAX_LENGTH} characters, got {len(text)}"
        )
    return text


def self_check(text):
    """Pin the exact final text so an accidental edit fails loudly."""
    validate(text)
    assert len(text) == EXPECTED_LENGTH, f"expected {EXPECTED_LENGTH} chars"
    positions = [text.index(detail) for detail in REQUIRED]
    assert positions == sorted(positions), "required details out of order"
    assert text.startswith("3:04 a.m.:"), "timestamp must open the line"
    assert text.endswith("I'll say nothing."), "closing vow must end the line"
    assert "'just the corner'" in text, "whispered excuse must survive"


def main():
    self_check(ENTRY)
    data = (validate(ENTRY) + "\n").encode("utf-8")
    try:
        OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
        OUTPUT_PATH.write_bytes(data)
        out_path = OUTPUT_PATH
    except OSError:
        # Fallback for local runs where /output is not writable.
        out_path = Path(os.getcwd()) / "output" / "entry.txt"
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_bytes(data)
    print(f"wrote {len(ENTRY)} chars to {out_path}")


if __name__ == "__main__":
    main()
