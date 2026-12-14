#!/usr/bin/env python3
"""One-line late excuse entry.

Revision note: from 12 fresh candidates (smart lock, Roomba, elevator,
toddler, washer, pigeon, printer, intercom, appliances, goldfish,
self-checkout, thermostat), the toddler/toy-oven line won on freshness
and its concrete artifact ending; revised once to name Maya and land
on 'bake them back' instead of a plain explanation. The ransom of
three raisins plus a dinosaur sticker is the punchline artifact:
a toddler-priced toll, paid in snack currency, that makes the delay
feel witnessed rather than merely claimed.
"""
import os

LINE = (
    "Sorry I'm late — Maya, my neighbor's toddler, hid my keys in her "
    "toy oven and charged me three raisins and a dinosaur sticker to "
    "bake them back."
)


def main():
    for target in ("/output/entry.txt", "./output/entry.txt"):
        try:
            os.makedirs(os.path.dirname(target), exist_ok=True)
            with open(target, "w", encoding="utf-8") as fh:
                fh.write(LINE)
            print(LINE)
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt")


if __name__ == "__main__":
    main()
