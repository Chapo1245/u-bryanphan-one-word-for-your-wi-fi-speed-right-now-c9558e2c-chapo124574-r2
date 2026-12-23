import os

# One word for the speed, then a six-word note: the bird won, and knew it.
ENTRY = "Carrier-pigeon. It beat my email, then gloated."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
