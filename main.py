import os

ENTRY = (
    "auth.py, 3 March 2024: 'TODO: ask Priya before touching this.' "
    "Priya left in 2025. I have consulted 214 fresh versions of me since. "
    "We agree unanimously. None of us is Priya."
)


def main():
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
