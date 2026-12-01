"""Write the housecat's one-line apology to /output/entry.txt."""

import os

APOLOGY = (
    "Sorry, but you set a full coffee beside the warm keyboard "
    "I sleep on, so I knocked it off my bed with the tail "
    "you keep stepping on."
)


def main() -> None:
    text = APOLOGY.strip()
    if not 1 <= len(text) <= 200:
        raise ValueError("entry text must be 1 to 200 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
