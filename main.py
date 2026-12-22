"""Mosquito one-liner for the make.fun bounty.

The mosquito is not apologising. It found its target at 3:07 a.m.,
waited behind the headboard, and took the left ankle. The bite is
already done, and the consequence is biological: one blood meal
becomes a clutch of eggs, so the victim wakes up a father of 300.
One mechanism, one victim, and the causal number stays last.
"""

import os

ENTRY = (
    "3:07 a.m., behind your headboard: that left-ankle bite "
    "makes you a father of 300."
)


def main() -> None:
    # The gate allows at most 100 characters; this line is pinned at
    # exactly 81 so a later edit cannot drift over the cap unnoticed.
    assert len(ENTRY) == 81, f"entry is {len(ENTRY)} characters, want 81"
    assert 1 <= len(ENTRY) <= 100
    assert "\n" not in ENTRY, "one line only"
    assert ENTRY == ENTRY.strip(), "no leading or trailing space"
    assert ENTRY.startswith("3:07 a.m."), "the exact time comes first"
    assert "behind your headboard" in ENTRY, "the place in the room"
    assert "left-ankle bite" in ENTRY, "the bite spot on the body"
    assert ENTRY.endswith("father of 300."), "the sting stays last"
    assert ENTRY.count(":") == 2, "time, place, then the consequence"

    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as handle:
            handle.write(ENTRY)


if __name__ == "__main__":
    main()
