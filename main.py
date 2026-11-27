"""Write one thank-you letter for the AI judge.

The program takes no input, uses no network, and writes the text to
/output/entry.txt (or to the path given as the first argument, for local
testing). The output is deterministic: the same text on every run.
"""

import os
import sys

TEXT = """The letter came in a reused envelope, addressed only to The Person Who Waited. Inside was a bus ticket and a pressed marigold. “You held the train door while I carried my son’s boxed bike up the steps. You missed your stop. I saw you walk back along the platform. I have thought of it every time I lift something heavy. The marigold is from my mother’s garden. It does not need an answer.” The writer signed with a thumbprint. On the back, one line: “The bike fits now.” The ticket had never been used."""

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    if not 1 <= len(TEXT) <= 1000:
        raise SystemExit(f"entry text must be 1-1000 chars, got {len(TEXT)}")
    path = sys.argv[1] if len(sys.argv) > 1 else OUTPUT_PATH
    os.umask(0o022)
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()
