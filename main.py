"""The End Is Nigh: Funniest Doomsday Prediction (variant 2).

Writes one line to $OUTPUT_DIR/entry.txt: the day the world ends,
followed by a short funny reason.

The joke: 19 January 2038 is the real Unix 32-bit clock overflow.
At 03:14:07 UTC the signed 32-bit seconds counter wraps and every
affected clock rewinds to 1 January 1970. The date is not decoration,
it is the mechanism: the world does not end in fire or flood, it ends
because time itself runs out of numbers and rewinds past the future.
"""

import os
import sys

# One concrete date, one concrete mechanism, one breath.
# 19 January 2038: the day the world's clocks overflow and snap back to 1970.
ENTRY = (
    "The world ends 19 January 2038, when the world's clocks overflow "
    "and snap back to 1970, deleting tomorrow."
)


def main() -> int:
    """Write the single prediction line to entry.txt in the output dir."""
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)

    line = ENTRY.strip()
    if not line or len(line) > 200:
        print("entry line must be 1-200 characters", file=sys.stderr)
        return 1

    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
