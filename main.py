"""Write the one-line cheeseburger recipe to /output/entry.txt (<=160 chars)."""

import os

BUN = "Toast a soft bun"
PATTY = "sear a thin salted beef patty"
CHEESE = "melt American cheese on it"
TOPPINGS = "add pickles, diced onion, ketchup and mustard"
FINISH = "wrap warm"

LINE = f"{BUN}; {PATTY}, {CHEESE}, {TOPPINGS}, {FINISH}."

assert 1 <= len(LINE) <= 160, len(LINE)
assert "\n" not in LINE


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
