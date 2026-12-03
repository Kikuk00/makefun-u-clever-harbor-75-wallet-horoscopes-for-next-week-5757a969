#!/usr/bin/env python3
"""Wallet Horoscopes for Next Week.

Writes one horoscope line (at most 20 words, at most 140 characters)
forecasting next week for a crypto wallet, to /output/entry.txt.
Standard library only, deterministic, no network.
"""

import os

LINE = "Next week, the stars align your sell button with the exact bottom \u2014 then watch you buy the top again."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
