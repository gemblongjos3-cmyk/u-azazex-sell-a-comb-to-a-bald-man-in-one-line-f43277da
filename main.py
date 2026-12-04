"""Entry for make.fun's "Sell a Comb to a Bald Man in One Line" bounty.

Menjual status botak itu sendiri; dua pukulan berurutan ('Bald is a choice' + 'regrets are free') dan reframing botak sebagai pilihan.
See SCORECARD.md for the panel.
"""

import os

# The winning entry, chosen from scored candidates — see SCORECARD.md for the panel.
ENTRY = 'Bald is a choice, sir — this comb is $4 and keeps the choice looking intentional. Today only, regrets are free.'

OUTPUT_PATH = "/output/entry.txt"


def get_entry() -> str:
    """Return the winning entry, byte for byte.

    Panel pick (9,1/10): Menjual status botak itu sendiri; 'regrets are free' mendarat di kata terakhir.
    See SCORECARD.md for the full panel.
    """
    return 'Bald is a choice, sir — this comb is $4 and keeps the choice looking intentional. Today only, regrets are free.'


def main() -> None:
    """Write the winning entry to the output path."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(get_entry())


if __name__ == "__main__":
    main()
