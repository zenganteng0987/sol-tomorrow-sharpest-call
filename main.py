import os

ENTRY = (
    "SOL closes tomorrow, Dec 10, at $59.40: sellers defend today's "
    "$63.27 high, forcing late perp longs who chased the 5.7% bounce to unwind."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
