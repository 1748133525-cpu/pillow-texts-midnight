"""Write one midnight text message from a pillow to /output/entry.txt."""

from pathlib import Path

MESSAGE = (
    "hey, pillow here. you've flipped me 9 times, cried once, "
    "and still won't sleep. i'm unionizing at dawn."
)
OUTPUT_PATH = Path("/output/entry.txt")


def validate_message(message: str) -> None:
    """Assert the bounty constraints before anything is written."""
    assert 1 <= len(message) <= 140, "message must be 1-140 characters"
    assert message == message.strip(), "message must not have outer whitespace"
    assert "\n" not in message and "\r" not in message, "message must be one line"


def main() -> None:
    validate_message(MESSAGE)

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(MESSAGE + "\n", encoding="utf-8")

    # Read the file back so a silent write problem cannot pass as success.
    written = OUTPUT_PATH.read_text(encoding="utf-8")
    assert written == MESSAGE + "\n", "output file must contain exactly the message"
    assert written.splitlines() == [MESSAGE], "output file must contain one line"

    print(MESSAGE)


if __name__ == "__main__":
    main()
