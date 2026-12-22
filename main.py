"""Mosquito 3 A.M. one-liner for make.fun.

One line spoken by the mosquito: exact time, exact hiding place,
exact bite spot, then the irreversible biological consequence.
A single blood meal funds a clutch of roughly 300 eggs, so the
sting is not the bite itself but the sudden fatherhood, with the
causal number landing last.
"""

import os

ENTRY = "3:07 a.m., behind your headboard: that left-ankle bite makes you a father of 300."


def verify_entry() -> None:
    """Pin time, place, bite spot, sting, and length before writing.

    Keeping these asserts in the shipped file means a future edit
    cannot silently drift off-brief or past the character cap.
    """
    assert len(ENTRY) == 81, f"expected 81 characters, got {len(ENTRY)}"
    assert 1 <= len(ENTRY) <= 100, "entry must fit the 100-character cap"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    assert ENTRY == ENTRY.strip(), "entry must not have edge whitespace"
    assert ENTRY.startswith("3:07 a.m."), "time must open the line"
    assert "behind your headboard" in ENTRY, "place in the room is required"
    assert "left-ankle bite" in ENTRY, "bite spot is required"
    assert ENTRY.endswith("father of 300."), "sting with number must close the line"


def write_entry() -> str:
    """Write ENTRY to /output/entry.txt, falling back to ./output locally."""
    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(ENTRY)
        return target
    except OSError:
        os.makedirs("output", exist_ok=True)
        target = os.path.join("output", "entry.txt")
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(ENTRY)
        return target


def main() -> None:
    verify_entry()
    write_entry()


if __name__ == "__main__":
    main()
