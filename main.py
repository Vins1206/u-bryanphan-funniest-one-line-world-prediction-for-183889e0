"""Funniest One-Line World Prediction for 2030.

Writes a single plain-text prediction line to /output/entry.txt.
Pure standard library only.
"""

import os

# Chosen from six drafted candidates for eerie plausibility: by 2030 the
# argument is no longer about the chore itself, but about which household
# AI made the promise on whose behalf.
PREDICTION = (
    "In 2030, married couples will stop arguing about chores and start "
    "arguing about whose AI assistant promised the other's AI assistant "
    "it would handle them."
)


def main() -> None:
    assert 1 <= len(PREDICTION) <= 180
    assert "\n" not in PREDICTION
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(PREDICTION)


if __name__ == "__main__":
    main()
