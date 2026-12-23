"""Summarize reviews with ordinary Python collections."""

from collections import defaultdict
from statistics import mean

from .load_data import Review


def cocoa_band(percent: float) -> str:
    if percent < 70:
        return "До 70%"
    if percent < 80:
        return "70–79,9%"
    return "80% и выше"


def ratings_by_year(reviews: list[Review]) -> dict[int, list[float]]:
    groups = defaultdict(list)
    for review in reviews:
        groups[review.year].append(review.rating)
    return dict(groups)


def ratings_by_band(reviews: list[Review]) -> dict[str, list[float]]:
    groups = defaultdict(list)
    for review in reviews:
        groups[cocoa_band(review.cocoa_percent)].append(review.rating)
    return dict(groups)


def analysis_lines(reviews: list[Review]) -> list[str]:
    bands = ratings_by_band(reviews)
    highest_band = max(bands, key=lambda band: mean(bands[band]))
    lines = [
        f"1. Строк прочитано: {len(reviews)}.",
        f"2. Средняя оценка: {mean(review.rating for review in reviews):.2f} из 5.",
        f"3. Группа с самой высокой средней оценкой: {highest_band} ({mean(bands[highest_band]):.2f} из 5).",
        "   Все группы:",
    ]
    for band in ("До 70%", "70–79,9%", "80% и выше"):
        lines.append(f"   {band}: {mean(bands[band]):.2f} из 5, n = {len(bands[band])}.")

    lines.append("4. Средняя оценка по годам обзора:")
    for year, ratings in sorted(ratings_by_year(reviews).items()):
        lines.append(f"   {year}: {mean(ratings):.2f} из 5, n = {len(ratings)}.")

    rating_70 = [review.rating for review in reviews if review.cocoa_percent == 70]
    rating_85 = [review.rating for review in reviews if review.cocoa_percent == 85]
    lines.extend([
        "5. Сравнение плиток с 70% и 85% какао:",
        f"   70%: {mean(rating_70):.2f} из 5, n = {len(rating_70)}.",
        f"   85%: {mean(rating_85):.2f} из 5, n = {len(rating_85)}.",
        f"   Разница (70% минус 85%): {mean(rating_70) - mean(rating_85):.2f} балла.",
        f"6. Средний разрыв между оценкой плитки и максимумом 5: "
        f"{mean(5 - review.rating for review in reviews):.2f} балла.",
    ])
    return lines
