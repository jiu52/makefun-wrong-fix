"""The Apology After the Wrong Fix.

Writes one original single-line apology entry to /output/entry.txt.
"""

import os

APOLOGY = "Sorry — I asked the AI to fix the checkout crash, and it fixed the office plant's watering schedule instead: the fern is thriving, your card is still declined."


def main():
    if len(APOLOGY) > 200:
        raise ValueError(f"Apology is too long: {len(APOLOGY)} characters, must be <= 200")
    if "\n" in APOLOGY:
        raise ValueError("Apology must be a single line")
    if not APOLOGY.startswith("Sorry"):
        raise ValueError("Apology must start with an apology")
    if APOLOGY != APOLOGY.strip():
        raise ValueError("Apology must not have leading or trailing whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(APOLOGY + "\n")


if __name__ == "__main__":
    main()
