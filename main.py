"""Emit the household plan for a Wi-Fi outage that refuses to end."""

from pathlib import Path

LINE = (
    "When the Wi-Fi dies for good, we ration the last phone battery like "
    "wartime chocolate, play charades for the weather forecast, and send "
    "Grandma next door because nobody can refuse her a hotspot and a biscuit."
)


def main() -> None:
    if len(LINE) > 240 or LINE.count(".") != 1:
        raise ValueError("the entry must stay a single short sentence")
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
