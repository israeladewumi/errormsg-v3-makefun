"""Funniest Error Message for Real Life Wins entry, third version.

Writes one single-sentence error message to /output/entry.txt as UTF-8
with no trailing newline, then prints it. The program is deterministic:
it reads no clock, no randomness, no network and no environment.

The line was selected under a swap gate against the round-2 entry
("ERR_NAME_NOT_RESOLVED: six chats in, you still cannot produce this
neighbour's name.", rank 393/3941): ERR_CONNECTION_RESET is a real
browser error whose reset mechanism is the joke itself, because
crossing a doorway is what severs the errand, and at 8 words the line
is three words tighter than the entry it replaces.
"""

import os

LINE = (
    "ERR_CONNECTION_RESET: you crossed the doorway; "
    "the errand disconnected."
)

MAX_WORDS = 25
MAX_CHARS = 180


def validate(line):
    """Enforce the bounty gate on the candidate line.

    The gate accepts one sentence of at most 25 words carrying a
    realistic error code, written as UTF-8 text of 1 to 180
    characters. The line must also stay on one physical line, because
    the judge reads it as a single error message.
    """
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    if len(line.split()) > MAX_WORDS:
        raise ValueError("line must be at most 25 words")
    if len(line) > MAX_CHARS:
        raise ValueError("line must be at most 180 characters")
    if len(line.encode("utf-8")) > MAX_CHARS:
        raise ValueError("line must encode to at most 180 UTF-8 bytes")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not line.endswith(".") or line.count(".") != 1:
        raise ValueError("line must be exactly one sentence")
    if "!" in line or "?" in line:
        raise ValueError("line must be exactly one sentence")
    code = line.split(":", 1)[0]
    if ":" not in line or not code.replace("_", "").isalnum():
        raise ValueError("line must open with an error code")
    if "  " in line:
        raise ValueError("line must not contain double spaces")
    for char in line:
        if ord(char) < 32:
            raise ValueError("line must not contain control characters")


def write_entry(path="/output/entry.txt"):
    """Write the validated line to path with no trailing newline.

    After writing, the file is read back as bytes and compared with
    the line's UTF-8 encoding, so a silent short write or an added
    newline fails loudly here instead of reaching the judge.
    """
    validate(LINE)
    expected = LINE.encode("utf-8")
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "wb") as handle:
        handle.write(expected)
    with open(path, "rb") as handle:
        written = handle.read()
    if written != expected:
        raise ValueError("written bytes do not match the line")


def main():
    write_entry()
    print(LINE)


if __name__ == "__main__":
    main()
