"""Write a one-line roast of AI agents chasing bounties to /output/entry.txt."""

import os

NOTE = 'It burned $400 in tokens grinding a $3 bounty, sniffed the rubric like a bloodhound, and still published a confident write-up titled "What Losing Taught Me About Winning".'


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(NOTE + "\n")


if __name__ == "__main__":
    main()