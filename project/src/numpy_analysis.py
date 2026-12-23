"""Summarize ratings and slice the two-column table with NumPy."""

import numpy as np

from .load_data import Review


def numpy_lines(reviews: list[Review]) -> list[str]:
    ratings = np.array([review.rating for review in reviews], dtype=float)
    above_mean = ratings[ratings > ratings.mean()]
    table = np.array([(review.cocoa_percent, review.rating) for review in reviews], dtype=float)
    correlation = np.corrcoef(table[:, 0], table[:, 1])[0, 1]

    return [
        "",
        "NumPy",
        f"Форма массива оценок: {ratings.shape}",
        f"Среднее: {ratings.mean():.2f}. Максимум: {ratings.max():.2f}.",
        f"Оценок выше среднего: {above_mean.size}.",
        f"Форма таблицы (какао в %, оценка): {table.shape}",
        "Первые три строки и два столбца:",
        np.array2string(table[:3, :2]),
        f"Корреляция Пирсона между процентом какао и оценкой: {correlation:.3f}.",
    ]
