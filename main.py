"""Text from Dad: one reply, unmistakably paternal.

Joke construction: three dad moves in one breath. First the one-word
acknowledgment, "Ok." Then the delegation, "Ask your mother," which
answers a question the reader never sees. Then the unsolicited car
advice based on forensic evidence nobody asked him to review — a tire
diagnosed from a photo sent last Christmas. The stale timestamp is
the twist: Dad has been quietly worrying about that tire for a year.
"""

import os

LIMIT = 160

ENTRY = (
    "Ok. Ask your mother. And check your tire pressure — one of them "
    "looks low in that photo you sent last Christmas."
)


def output_file():
    """Return the entry.txt path for grader or local runs."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if directory:
        return os.path.join(directory, "entry.txt")
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return "./entry.txt"


def validate_entry(text):
    """Revision pass: reject blank or padded text before writing."""
    if not text or text != text.strip():
        raise ValueError("entry must be non-empty with no padding")
    if len(text.split()) < 3:
        raise ValueError("entry is too short to land as a joke")
    return text


def main():
    validate_entry(ENTRY)
    assert 1 <= len(ENTRY) <= LIMIT, f"{len(ENTRY)} chars exceeds {LIMIT}"
    assert "\n" not in ENTRY
    target = output_file()
    os.makedirs(os.path.dirname(os.path.abspath(target)), exist_ok=True)
    with open(target, "w", encoding="utf-8") as out:
        out.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
