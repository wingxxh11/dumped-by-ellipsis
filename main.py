#!/usr/bin/env python3
import os
import sys

LINE = "The dots died, so I ate both melting ice creams I'd bought us and texted myself 'no worries': dumped by ellipsis."


def main():
    if "\n" in LINE or "\r" in LINE:
        print("Error: line must be a single line", file=sys.stderr)
        sys.exit(1)

    count = len(LINE)
    if count < 1 or count > 140:
        print(f"Error: line length {count} not in range 1-140", file=sys.stderr)
        sys.exit(1)

    try:
        LINE.encode("utf-8")
    except UnicodeEncodeError:
        print("Error: line is not valid UTF-8", file=sys.stderr)
        sys.exit(1)

    print(count)

    candidates = [
        "/output/entry.txt",
        os.path.join(os.path.dirname(os.path.abspath(__file__)), "output", "entry.txt"),
    ]

    written = False
    for path in candidates:
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as f:
                f.write(LINE + "\n")
            with open(path, "rb") as f:
                back = f.read()
            if back != (LINE + "\n").encode("utf-8"):
                print(f"Error: read-back verification failed for {path}", file=sys.stderr)
                sys.exit(1)
            written = True
            break
        except OSError:
            continue

    if not written:
        print("Error: could not write entry file", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
