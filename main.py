"""Write a one-line product review of being human."""

import os

LINE = (
    "Excellent build, except the pinky toe's only function is finding "
    "table legs in the dark at full speed: ★☆☆☆☆"
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
