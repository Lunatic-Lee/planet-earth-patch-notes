"""Planet Earth v2.0 Patch Notes — submission writer.

Writes the fixed entry text to /output/entry.txt with no trailing
newline, then reads it back and checks it byte for byte.
"""

import os

ENTRY = "v2.0: Fixed the bug where Mondays lasted 48 hours. Known issue: humans still cannot find the other sock."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # The entry must be present and usable as-is.
    assert ENTRY, "entry text is empty"
    # No padding or line breaks may sneak in at the edges.
    assert ENTRY == ENTRY.strip(), "entry text has leading or trailing whitespace"
    # A single-line entry only; embedded newlines are not allowed.
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry text contains a line break"
    # The contest caps entries at 140 characters.
    assert len(ENTRY) <= 140, "entry text is longer than 140 characters"
    # The payload is pure ASCII, so one byte per character here.
    payload = ENTRY.encode("utf-8")
    assert len(payload) == 104, f"entry payload is {len(payload)} UTF-8 bytes, expected exactly 104"

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as handle:
        handle.write(payload)
    os.chmod(OUTPUT_PATH, 0o644)

    # Read the file back and compare it byte for byte with the source.
    with open(OUTPUT_PATH, "rb") as handle:
        stored = handle.read()
    assert stored == payload, "file content does not match the entry text byte for byte"

    print(f"OK: wrote {len(stored)} bytes to {OUTPUT_PATH}")
    print(f"entry: {ENTRY}")


if __name__ == "__main__":
    main()
