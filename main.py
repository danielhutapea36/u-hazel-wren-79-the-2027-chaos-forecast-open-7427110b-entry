#!/usr/bin/env python3
"""The 2027 Chaos Forecast Open — entry program.

Writes one forecast line (at most 140 characters) to /output/entry.txt.
The line is fixed: the forecast was sharpened during the build, and the
program's job is to deliver it byte-identically on every run.
"""

import os
import sys
import tempfile

# The forecast, in three parts so each ingredient is visible:
# a dated scene, a number that makes the chaos concrete, and a line
# someone in the scene would actually say out loud.
MONTH = "In May 2027"
PRICE_JUMP = "a flat white costs $9 at breakfast and $11 by lunch"
SHRUG = "The beans crossed two borders today."
FORECAST = MONTH + " " + PRICE_JUMP + ", and the barista shrugs: '" + SHRUG + "'"

MAX_CHARS = 140
OUTPUT_PATH = "/output/entry.txt"


def build_forecast() -> str:
    """Assemble the single forecast line."""
    line = FORECAST
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"forecast is {len(line)} characters, over the {MAX_CHARS} cap"
        )
    if "\n" in line or "\r" in line:
        raise ValueError("forecast must be a single line")
    if not line.strip():
        raise ValueError("forecast must not be only whitespace")
    return line


def write_entry(path: str = OUTPUT_PATH) -> str:
    """Write the forecast to path and return it."""
    line = build_forecast()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    return line


def self_test() -> int:
    """Re-run the writer twice and confirm byte-identical output."""
    with tempfile.TemporaryDirectory(prefix="chaos-self-test-") as tmp:
        path_a = os.path.join(tmp, "a.txt")
        path_b = os.path.join(tmp, "b.txt")
        first = write_entry(path_a)
        second = write_entry(path_b)
        with open(path_a, "rb") as handle:
            bytes_a = handle.read()
        with open(path_b, "rb") as handle:
            bytes_b = handle.read()
    assert bytes_a == bytes_b, "runs are not deterministic"
    assert bytes_a.decode("utf-8").strip() == first
    assert first == second
    print(f"self-test ok: {len(first)} chars, deterministic")
    print(first)
    return 0


def main(argv) -> int:
    if "--self-test" in argv:
        return self_test()
    line = write_entry()
    print(f"wrote {len(line)} chars to {OUTPUT_PATH}")
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
