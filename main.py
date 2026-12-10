from pathlib import Path

LEVEL = "$60.35"
DAY = "Dec 10"
CATALYST = "2.9% core CPI after the Fed hike"
MECHANISM = "caps relief under $63.27"
FLOOR = "with $60.11 support holding perp unwinds above $58.63"


def sentence() -> str:
    return f"SOL closes {DAY} at {LEVEL}: {CATALYST} {MECHANISM}, {FLOOR}."


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(sentence(), encoding="utf-8")


if __name__ == "__main__":
    main()
