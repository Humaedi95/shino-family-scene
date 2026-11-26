"""Write one short family scene to /output/entry.txt.

A small domestic moment: Dad's Sunday burnt toast, a family ritual
everyone secretly loves.
"""

import os

SCENE = (
    "Every Sunday, Dad burns the toast on purpose and calls it "
    "'charcoal with character.' Mum butters it anyway, and the kids "
    "still fight over the blackest slice like it's the last biscuit "
    "in the tin."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SCENE)


if __name__ == "__main__":
    main()
