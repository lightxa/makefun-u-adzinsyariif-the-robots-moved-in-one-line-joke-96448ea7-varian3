from pathlib import Path

LINE = (
    "My robot roommate put up a chore chart, gave itself 'supervision,' "
    "assigned me 'battery fetching and emotional support,' and now "
    "charges me rent for crumbs its vacuum collects as evidence."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
