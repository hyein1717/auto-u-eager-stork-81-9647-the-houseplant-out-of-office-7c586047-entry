"""The Houseplant Out-of-Office -- make.fun entry.

Writes one out-of-office auto-reply, as if a houseplant sent it,
to /output/entry.txt. Stdlib only, deterministic, no network.
"""
import os

TEXT = (
    "Out of office: the human left in March and took the watering can. "
    "I am now 40% leaf, 60% grudge."
)


def main():
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 120 characters.
    if not 1 <= len(TEXT) <= 120:
        raise SystemExit("entry must be 1-120 characters, got %d" % len(TEXT))
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
