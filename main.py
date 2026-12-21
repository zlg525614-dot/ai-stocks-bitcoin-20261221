from pathlib import Path

ENTRY = (
    "AI stocks will beat Bitcoin over the next 12 months: they sell what every "
    "business must buy, compounding real cash flow, while Bitcoin earns nothing "
    "and lives on liquidity alone."
)

OUTPUT_PATH = Path("/output/entry.txt")
MIN_LENGTH = 1
MAX_LENGTH = 180


def main() -> None:
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("Entry must be a single line without line breaks.")
    if not (MIN_LENGTH <= len(ENTRY) <= MAX_LENGTH):
        raise ValueError(
            f"Entry length must be between {MIN_LENGTH} and {MAX_LENGTH} characters, got {len(ENTRY)}."
        )
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(f"{ENTRY}\n", encoding="utf-8")


if __name__ == "__main__":
    main()
