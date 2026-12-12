import os

TIP = (
    "Tip: Move clean laundry from bed to chair to keep your room tidy; "
    "congratulations, the chair is your wardrobe now."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TIP + "\n")


if __name__ == "__main__":
    main()
