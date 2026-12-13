"""Your Wallet's One-Line Yelp Review of Your Spending.

Writes one Yelp-style review in the wallet's own voice: a single
English line of 1 to 199 characters.

Craft, from the visible leaderboard titles of similar finished
one-line Yelp bounties (star rating up front, a named habit with a
count, a warm "would stay anyway" turn) plus this bounty's judge
brief: the rating does part of the joking, the wallet confesses in
first person, and the complaint is pinned to specifics only a wallet
would know -- fourteen months of a meditation app never opened, a
$129 air fryer still taped shut, payday emptied by Friday. Drafts
that listed three purchases read as a receipt, so the kept line
holds two purchases and turns once, warmly, at the end: the folded
$20 kept "for luck" is not the luck; the wallet is. An earlier draft
said "eleven renewals of a meditation app he sleeps through"; naming
the app and counting the months ("Fourteen months of Calm he never
opens") is sharper and more wallet-specific, so it replaced it.
"""

import os
from pathlib import Path

MAX_CHARS = 199

REVIEW = (
    "2 stars. Fourteen months of Calm he never opens, a $129 air "
    "fryer still taped shut, and payday emptied by Friday — then he "
    "tucks in one folded $20 'for luck.' Darling, I am the luck."
)


def validate(review: str) -> str:
    """Return the review unchanged, or fail before anything is written."""
    if not 1 <= len(review) <= MAX_CHARS:
        raise ValueError("review must be 1 to 199 characters")
    if "\n" in review:
        raise ValueError("review must be one line")
    if "star" not in review:
        raise ValueError("review must carry its star rating")
    return review


def main() -> None:
    review = validate(REVIEW)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(review + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
