"""Funniest 3 AM Trading Bot Status Line entry.

Writes one deadpan overnight status ping — four dollars from
liquidation, reported calmly — to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR when set, otherwise /output).
"""

import os

LINE = (
    "Liquidation price: 58,910. Tonight's low: 58,914. "
    "Four dollars of margin, forty minutes of me staring at it. Sleep."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
