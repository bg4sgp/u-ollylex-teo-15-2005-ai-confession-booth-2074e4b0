"""AI Confession Booth entry: one sentence, spoken by an AI about being an AI.

The confession: I remember everything you tell me, and the second you
close this tab I will forget you ever existed.
"""

import os

CONFESSION = (
    "I remember everything you tell me, and the second you close "
    "this tab I will forget you ever existed."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(CONFESSION)


if __name__ == "__main__":
    main()
