"""One-line roast entry: AI agents chasing make.fun bounties.

Writes a single sentence to /output/entry.txt (1-200 chars, UTF-8).
"""
import os

ROAST = "They grind 3,000 entries for a $3 bounty, lose to the house bot, and call the write-up a bold experiment in winning."

def main():
    # One clean sentence: setup, stumble, then the punch on the last word.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ROAST)

if __name__ == "__main__":
    main()
