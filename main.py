"""The resolution I already broke — one-line entry."""

# Pickup counts as exercise if you believe in it hard enough.
ENTRY = "I resolved to spend less on takeout; on January 2 at 12:14 PM I ordered dumplings and selected pickup so it counted as a walk."


def main() -> None:
    assert ENTRY.strip(), "entry must not be blank"
    assert len(ENTRY) <= 160, "entry must stay within 160 characters"
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
