"""Write one reusable image formula for a make.fun bounty."""

import os
import sys

TEXT = "My mother from the fridge photo: round face, left eyebrow higher, mole under the right eye, hair pulled back tight. Light: kitchen bulb, 2700K, no flash. Three scenes: cutting bread, asleep in the chair, standing in the doorway. I check the mole and the eyebrow first, always."


def output_dir() -> str:
    if "MAKEFUN_OUTPUT_DIR" in os.environ:
        return os.environ["MAKEFUN_OUTPUT_DIR"]
    if "OUTPUT_DIR" in os.environ:
        return os.environ["OUTPUT_DIR"]
    return "/output"


def main() -> None:
    text = TEXT
    assert 1 <= len(text) <= 280
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    print(len(text), file=sys.stderr)


if __name__ == "__main__":
    main()
