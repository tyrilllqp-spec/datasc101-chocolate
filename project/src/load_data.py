"""Read the fields used in the analysis from the original CSV."""

import csv
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Review:
    year: int
    bean_origin: str
    cocoa_percent: float
    rating: float


def load_data(path: Path) -> list[Review]:
    with path.open(encoding="utf-8-sig", newline="") as file:
        return [
            Review(
                year=int(row["review_date"]),
                bean_origin=row["country_of_bean_origin"].strip(),
                cocoa_percent=float(row["cocoa_percent"].strip().removesuffix("%")),
                rating=float(row["rating"]),
            )
            for row in csv.DictReader(file)
        ]
