"""The One Reply That Ends Any Group-Chat Argument.

Writes the single final entry to /output/entry.txt.
For local testing, set OUTPUT_PATH to override the destination.
"""

import os

ENTRY = (
    "Screenshots sent to Mom at 9:41. She's typing. Dad's typing. "
    "Grandma just liked one. Run."
)


def main() -> None:
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
