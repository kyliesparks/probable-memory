import argparse


NOTES = (
    "Create a branch for each change.",
    "Run the tests before committing.",
    "Open a pull request for review.",
)


def find_notes(query: str) -> list[str]:
    return [note for note in NOTES if query in note]


def main() -> None:
    parser = argparse.ArgumentParser(description="Search sample workflow notes.")
    parser.add_argument("query", help="Case-sensitive text to find")
    args = parser.parse_args()

    matches = find_notes(args.query)
    print("\n".join(matches) if matches else "No matching notes.")


if __name__ == "__main__":
    main()
