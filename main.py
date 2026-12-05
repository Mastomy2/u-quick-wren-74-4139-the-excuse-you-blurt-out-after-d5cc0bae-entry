"""The excuse you blurt out after wiping production.

Writes the single contest line to /output/entry.txt.

The line, weighed against the judge's brief (most important first):
1. On-topic: an excuse offered the instant the production database is
   gone, after a migration wiped it.
2. Comic surprise: "idempotent" is the word every developer trusts to
   mean "safe to run again" - here it means the destruction repeats
   perfectly, every single time.
3. Sounds like a real first-second blurt: "Relax —" is what someone
   says before they realise how bad it is.
4. Specific developer texture: migration, idempotent, production -
   the trade's own words, doing the joke's work.
5. The joke is complete inside the one line, no explanation attached.
"""

import os

LINE = (
    "Relax \u2014 the migration was idempotent: it deletes production "
    "exactly the same way every time."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
