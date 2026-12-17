"""An umbrella explains its disappearance in its own voice: it did
not get lost, it resigned after years of being remembered only
when the sky opened and the wind turned personal.
"""

import os

EXCUSE = (
    "I didn't vanish, I resigned mid-rain. You only remember I exist "
    "when it's pouring, then hold me like a lightning rod, so my ribs "
    "have filed for divorce and moved in with a taxi."
)


def explain() -> None:
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if folder:
        os.makedirs(folder, exist_ok=True)
        with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(EXCUSE + "\n")
    print(EXCUSE)  # one line, 177 characters (limit 280)


if __name__ == "__main__":
    explain()
