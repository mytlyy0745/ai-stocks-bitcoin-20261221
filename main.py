"""One-line call: AI stocks or Bitcoin over the next year."""

import os

LINE = (
    "Over the next year, AI stocks beat Bitcoin: capex becomes earnings, "
    "earnings become buybacks; Bitcoin only hopes the next buyer pays more for scarcity."
)


def main() -> None:
    assert 1 <= len(LINE) <= 180, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
