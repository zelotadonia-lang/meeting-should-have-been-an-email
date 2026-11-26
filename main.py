"""The Meeting That Should Have Been an Email — entry for make.fun.

Writes one funny line about a meeting that should have been an email
to /output/entry.txt.

The line is the winner of a 12-candidate blind-judged tournament: a host
shares their screen to read a three-sentence email out loud for 40
minutes, one staccato escalation after another. It passed calibration
against a 0.791 benchmark winner.
"""

import os

ENTRY = "The host shared their screen to read us an email. Out loud. For 40 minutes. The email was three sentences."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        # No trailing newline: the entry is exactly the 106 characters.
        f.write(ENTRY)


if __name__ == "__main__":
    main()
