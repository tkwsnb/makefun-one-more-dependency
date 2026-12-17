from pathlib import Path

EXCUSE_SETUP = (
    "I only need one more dependency: a 12MB package that checks if a number is odd"
)
EXCUSE_JUSTIFICATION = (
    "because writing % 2 myself would be unmaintainable "
    "and its 47 transitive friends already moved in."
)
OUTPUT_PATH = Path("/output/entry.txt")


def build_entry_text() -> str:
    return ", ".join((EXCUSE_SETUP, EXCUSE_JUSTIFICATION))


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(build_entry_text().encode("utf-8"))


if __name__ == "__main__":
    main()
