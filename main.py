from pathlib import Path

EXCUSE = "Sorry, I was not sleeping; I was mentally rehearsing my part with my eyes closed for dramatic effect."


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(EXCUSE + "\n", encoding="utf-8")
    print(EXCUSE)


if __name__ == "__main__":
    main()
