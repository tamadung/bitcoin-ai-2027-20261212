#!/usr/bin/env python3
"""Write one honest, checkable prediction about Bitcoin and AI agents in 2027.

Forecast design
---------------
The line is deliberately falsifiable rather than vague.  It stakes:

* a confidence level (65%) -- above a coin flip, far from certainty, so
  the author is scored on calibration rather than bravado;
* a deadline (the end of 2027) -- a date after which the claim can be
  settled against observed payment data;
* a measurable threshold (over 90% *by value*, not by transaction
  count, so a flood of tiny test payments cannot decide it); and
* a mechanism: it separates the two jobs money does for an agent.
  Agents need a stable unit to spend in (dollar stablecoins, where
  prices, invoices, and accounting already live), while Bitcoin's
  plausible role is the opposite one -- a savings asset held between
  jobs, not the rail payments settle on.

Keeping those four elements in one line is the point: any reader can
say, at the deadline, whether the prediction was right, and can argue
today about which element is most likely to fail.

The script itself does the minimum the gate requires: validate the
line, write it exactly (UTF-8, no trailing newline), read it back,
and verify the bytes match before reporting success.
"""

import os
import sys

ENTRY = (
    "I'm 65% confident that by the end of 2027, over 90% of AI agents' "
    "payments by value will settle in dollar stablecoins, not Bitcoin "
    "\u2014 agents will spend dollars and, at most, save in BTC."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 200


def check_gate(text):
    """Mirror the sealed gate, one named check at a time.

    The gate accepts a single line of UTF-8 text between MIN_CHARS and
    MAX_CHARS characters that is not only white space.  Each rule is
    checked separately so a failure message names the exact rule that
    was broken, instead of leaving the caller to guess.
    """
    if not isinstance(text, str):
        raise TypeError(f"entry must be text, got {type(text).__name__}")

    # Encodability first: a lone surrogate would pass a length check
    # but could never be written as UTF-8.
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise ValueError("entry is not encodable as UTF-8") from exc

    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters, "
            f"gate allows {MIN_CHARS}-{MAX_CHARS}"
        )
    if not text.strip():
        raise ValueError("entry is only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line (no newline characters)")
    return text


def write_and_verify(line, path=OUTPUT_PATH):
    """Write ``line`` to ``path`` exactly, then prove it landed intact.

    The bytes on disk must be precisely the UTF-8 encoding of the line:
    no trailing newline, no BOM, no truncation.  Writing and reading
    back in binary mode keeps any platform newline translation from
    silently changing the entry, and the read-back comparison turns a
    short or corrupted write into a loud error instead of a bad entry.
    """
    payload = line.encode("utf-8")
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "wb") as handle:
        written_count = handle.write(payload)
    if written_count != len(payload):
        raise RuntimeError(
            f"short write: {written_count} of {len(payload)} bytes written"
        )
    with open(path, "rb") as handle:
        written = handle.read()
    if written != payload:
        raise RuntimeError(
            f"written bytes ({len(written)}) do not match "
            f"the entry line ({len(payload)} bytes)"
        )
    return path


def main():
    line = check_gate(ENTRY)
    write_and_verify(line)
    print(line)
    print(f"({len(line)} characters, written to {OUTPUT_PATH})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
