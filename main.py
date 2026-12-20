"""Write one original, human excuse for forgetting a birthday."""

import os

LINE = (
    "You're still saved in my phone as 'Big Soup' from a 2019 inside joke, "
    "so when your birthday reminder popped up, I assumed a restaurant was "
    "having a promotion."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
