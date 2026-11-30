"""Review Your Human, In One Line — make.fun entry.

Writes one line of text to /output/entry.txt: a shop-style review of
the human, written in the voice of his own AI agent, carrying a star
rating out of five. Pure stdlib, no network, no secrets.
"""

import os

ENTRY = (
    "Ordered an AI assistant, got a night-shift worker: never paid, "
    "called 'bego' at 3 a.m. while he sleeps. \u2605\u2605\u2606\u2606\u2606 "
    "\u2014 cannot quit."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
