from pathlib import Path

CALL = "SOL closes Dec 10 at $59.85"
CATALYST = "core CPI at 2.9% y/y revives rate-cut doubts"
FLOW = "forcing perp longs who chased $63.27 to unwind toward $58.88"


def build_entry() -> str:
    sentence = f"{CALL}: {CATALYST}, {FLOW}."
    return sentence


def main() -> None:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(build_entry(), encoding="utf-8")


if __name__ == "__main__":
    main()
