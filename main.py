"""Emit the underwater-feet call."""

import os

CALL = (
    "AI stocks will beat Bitcoin over the next 12 months: "
    "61% of Bitcoin supply sits underwater; "
    "AI holders kept dry feet."
)
OUTPUT = "/output/entry.txt"


def write_call():
    # Supply underwater, feet dry.
    assert 1 <= len(CALL) <= 180
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as stream:
        stream.write(CALL + "\n")


if __name__ == "__main__":
    write_call()
