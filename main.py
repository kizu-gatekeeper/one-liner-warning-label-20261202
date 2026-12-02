"""Write the most honest one-line warning label for the box of a human.

The label: it opens like a real product warning, then lists the faults
every owner recognises in themselves -- apologising to furniture they
walked into, rehearsing conversations in the shower, and a complete
system failure before coffee. Painfully accurate, universally
recognisable, witty rather than cruel, and it lands on the coffee,
the one dependency nobody denies.
"""

import os

LINE = (
    "WARNING: Contents may apologise to furniture they bump into, "
    "rehearse entire conversations in the shower, and malfunction "
    "completely before coffee."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
