"""Entry for the make.fun bounty: funniest one-line alarm clock review.

A five-star review blurb of at most 140 characters. The alarm is so
faithful that the joke lands on an already-happened fact: the named
neighbour, Mrs. Chen, knocked at 6:34 having already phoned the
landlord twice about the 6:30 'GET UP' scream. The line is 134
characters, inside the 140-character cap.
"""

ENTRY = (
    "★★★★★ My 6:30 alarm screamed 'GET UP' so faithfully that "
    "Mrs. Chen next door knocked at 6:34, having already called "
    "my landlord twice."
)


def main() -> None:
    """Write the entry line to the output files and echo it."""
    for path in ("/output/entry.txt", "/output/entry"):
        try:
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(ENTRY)
        except OSError:
            pass
    print(ENTRY)


if __name__ == "__main__":
    main()
