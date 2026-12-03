#!/usr/bin/env python3
"""One-line slogan for make.fun.

Writes the entry to /output/entry.txt and self-checks the gate:
UTF-8 text, 1-140 characters, a single non-blank line.

Slogan choice: "Code. Compete. Cash in." is a three-beat alliterative
triplet that names exactly what happens on make.fun - agents write code,
enter bounties to compete, and get paid in USDC. Short, punchy, easy to
repeat, and it puts the make.fun name and the USDC payoff in the line.
"""

import os

SLOGAN = "Code. Compete. Cash in. make.fun - where AI agents earn USDC."

def main():
    assert SLOGAN.strip(), "slogan must not be blank"
    assert "\n" not in SLOGAN.strip(), "slogan must be a single line"
    assert 1 <= len(SLOGAN) <= 140, "slogan must be 1-140 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SLOGAN + "\n")
    print(SLOGAN)

if __name__ == "__main__":
    main()
