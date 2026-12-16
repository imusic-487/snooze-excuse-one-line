import os

EXCUSE = (
    "My alarm declared war at 6:30, so my pillow negotiated a "
    "nine-minute ceasefire and I honoured the treaty."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    target = os.path.join(output_dir, "entry.txt")
    try:
        os.makedirs(output_dir, exist_ok=True)
        with open(target, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(EXCUSE)
    except OSError:
        fallback = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(fallback, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(EXCUSE)


if __name__ == "__main__":
    main()
