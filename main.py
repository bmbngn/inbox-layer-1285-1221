# SPDX-License-Identifier: MIT
"""One-line out-of-office auto-reply entry.

The joke is built on a concrete, already-lost inbox rather than the
stock beach / never-reply / ask-a-colleague angles: the sender left
with a specific mountain of unread mail, and the new message is not
being ignored so much as deposited in the next archaeological layer.
The callback number (1,284 unread -> layer 1,285) makes the punchline
land as a small piece of arithmetic the reader completes instantly.
"""

import os

ENTRY = (
    "Out until Monday. I left with 1,284 unread emails, so yours "
    "isn't being ignored \u2014 future archaeologists will find it "
    "in layer 1,285."
)

MAX_CHARS = 200


def validate(text):
    """Check the sealed gate's rules before anything is written."""
    if not isinstance(text, str):
        raise TypeError("entry must be text")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, limit is %d" % (len(text), MAX_CHARS)
        )
    # The line must read as an away message, not a stray one-liner:
    # it opens by saying the sender is out and when they return.
    if not text.startswith("Out until"):
        raise ValueError("entry must open as an out-of-office reply")
    return text


def entry_stats(text):
    """Small diagnostic used when checking the line by hand.

    Reports the character count against the gate limit and confirms
    the two numbers in the joke still form the intended callback:
    the unread count in the setup and the layer number one higher
    in the punchline. If either number is ever edited, this check
    fails loudly instead of silently breaking the gag.
    """
    if "1,284 unread" not in text:
        raise ValueError("setup number missing from entry")
    if "layer 1,285" not in text:
        raise ValueError("punchline layer number missing from entry")
    return {"chars": len(text), "limit": MAX_CHARS, "headroom": MAX_CHARS - len(text)}


def main():
    text = validate(ENTRY)
    entry_stats(text)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
