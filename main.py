"""Mosquito one-liner, rebuilt after the competition opened.

The brief wants one line from the mosquito at 3 a.m. naming the
time, the place in the room, and the bite spot. The mechanism is
the irreversible consequence: the bite is already done, and one
blood meal becomes a clutch of eggs, so the victim is a father
of 300. The causal number stays last as the sting.
"""

import os

ENTRY = (
    "3:07 a.m., behind your headboard: that left-ankle bite "
    "makes you a father of 300."
)


def check_entry() -> None:
    # Cap is 100 characters; this line is pinned at exactly 81.
    assert len(ENTRY) == 81, f"entry is {len(ENTRY)} characters"
    assert 1 <= len(ENTRY) <= 100
    assert "\n" not in ENTRY, "one line only"
    assert ENTRY == ENTRY.strip(), "no edge whitespace"
    assert ENTRY.startswith("3:07 a.m."), "exact time first"
    assert "behind your headboard" in ENTRY, "place in the room"
    assert "left-ankle bite" in ENTRY, "bite spot on the body"
    assert ENTRY.endswith("father of 300."), "sting stays last"


def main() -> None:
    check_entry()
    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(ENTRY)


if __name__ == "__main__":
    main()
