import os

LINE = (
    "Hi, it's your balance: $9.08. At 2:07 A.M. you spent $41.67 on "
    "300 tiny plastic ducks. Congratulations, we now have 300 dependents."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
