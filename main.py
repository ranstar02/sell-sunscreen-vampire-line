"""Write the one-line sunscreen pitch for a vampire to /output/entry.txt.

The line: a vampire is four hundred years young and one sunburn from dust,
so the only anti-aging cream an immortal actually needs is sunscreen.
Both the sunscreen and the vampire are named outright; the joke is the
twist on the vampire's real problem (the sun is his one remaining death),
not a coffin, mirror, or garlic gag.
"""

ENTRY = (
    "Four hundred years young and one sunburn from dust \u2014 this "
    "sunscreen is the only anti-aging cream a vampire actually needs."
)

MAX_LENGTH = 199
MAX_BYTES = 199  # gate lokal memverifikasi panjang dalam byte UTF-8 (ENTRY: 122 karakter = 124 byte karena em dash \u2014)

OUTPUT_PATHS = ["/output/entry.txt", "./output/entry.txt"]


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_LENGTH, "entry must be 1-199 characters"
    assert len(ENTRY.encode("utf-8")) <= MAX_BYTES, "entry must be at most 199 bytes UTF-8"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    assert "sunscreen" in ENTRY.lower(), "entry must name the sunscreen"
    assert "vampire" in ENTRY.lower(), "entry must name the vampire"

    written_path = None
    last_error = None
    for path in OUTPUT_PATHS:
        try:
            with open(path, "w", encoding="utf-8") as f:
                f.write(ENTRY)
            written_path = path
            break
        except OSError as exc:  # e.g. /output not writable; try the fallback
            last_error = exc
    if written_path is None:
        raise RuntimeError(f"could not write entry: {last_error}")

    with open(written_path, "r", encoding="utf-8") as f:
        read_back = f.read()
    assert read_back == ENTRY, "round-trip mismatch"

    print(ENTRY)
    print(f"characters: {len(ENTRY)}")
    print(f"bytes (UTF-8): {len(ENTRY.encode('utf-8'))}")
    print(f"wrote: {written_path}")


if __name__ == "__main__":
    main()
