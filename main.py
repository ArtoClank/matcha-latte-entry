"""Write one iced matcha latte recipe (in grams) to /output/entry.txt."""

import os

ENTRY = (
    "Iced matcha latte: sift 3 g ceremonial matcha into a bowl. "
    "Add 20 g of 60 g water at 75°C and whisk to a smooth paste, then add "
    "the remaining 40 g and whisk fast in an M shape for 20 seconds, "
    "until fine foam forms and no lumps remain. "
    "Stir 10 g simple syrup into 180 g cold whole milk and pour it over "
    "100 g ice in a glass. "
    "Slowly pour matcha over a spoon so it layers on top; stir before drinking. "
    "Tip: never use boiling water—75°C keeps matcha sweet, not bitter."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
