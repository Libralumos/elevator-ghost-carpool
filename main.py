from pathlib import Path

LINE = "I'm late because the elevator stopped at floor 6 for a ghost carpool, and seven ghosts all pressed every button."


def main() -> None:
    output = Path("/output") / "entry.txt"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(f"{LINE}\n", encoding="utf-8")


if __name__ == "__main__":
    main()
