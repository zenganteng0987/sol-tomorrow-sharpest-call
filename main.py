from pathlib import Path

CALL = "$60.35"
DAY = "Dec 10"
CATALYST = "Dec 8's $12.2M ETF outflow"
LEVEL = "after a $63.27 rejection"
MECHANISM = "leaves trapped perp longs fading toward $59.94 support"


def sentence() -> str:
    return f"SOL closes {DAY} at {CALL}: {CATALYST} {LEVEL} {MECHANISM}."


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(sentence(), encoding="utf-8")


if __name__ == "__main__":
    main()
