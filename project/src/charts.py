"""Generate the four project charts with Matplotlib."""

from pathlib import Path
from statistics import mean

import matplotlib

matplotlib.use("Agg")

from matplotlib import pyplot as plt
from matplotlib.ticker import MultipleLocator

from .analysis import ratings_by_band, ratings_by_year
from .load_data import Review

COCOA = "#75432c"
COPPER = "#b96a3b"


def save_by_year(reviews: list[Review], path: Path) -> None:
    years, groups = zip(*sorted(ratings_by_year(reviews).items()))
    fig, ax = plt.subplots(figsize=(9, 4))
    ax.plot(years, [mean(group) for group in groups], marker="o", color=COCOA)
    ax.xaxis.set_major_locator(MultipleLocator(2))
    ax.grid(axis="y", alpha=0.25)
    ax.set(title="Средняя оценка шоколада по годам", xlabel="Год обзора", ylabel="Средняя оценка из 5")
    fig.savefig(path, dpi=160, bbox_inches="tight")
    plt.close(fig)


def save_by_band(reviews: list[Review], path: Path) -> None:
    order = ("До 70%", "70–79,9%", "80% и выше")
    groups = ratings_by_band(reviews)
    scores = [mean(groups[band]) for band in order]
    fig, ax = plt.subplots(figsize=(7, 4))
    bars = ax.bar(order, scores, color=COCOA, width=0.62)
    ax.bar_label(bars, fmt="%.2f", padding=4)
    ax.set(title="Оценка по группам содержания какао", xlabel="Какао в плитке",
           ylabel="Средняя оценка из 5", ylim=(0, 5))
    fig.savefig(path, dpi=160, bbox_inches="tight")
    plt.close(fig)


def save_histogram(reviews: list[Review], path: Path) -> None:
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.hist([review.rating for review in reviews], bins=17, range=(0.875, 5.125),
            color=COCOA, edgecolor="white")
    ax.xaxis.set_major_locator(MultipleLocator(0.5))
    ax.set(title="Распределение оценок дегустаторов", xlabel="Оценка из 5", ylabel="Число обзоров")
    ax.grid(axis="y", alpha=0.22)
    ax.set_axisbelow(True)
    fig.savefig(path, dpi=160, bbox_inches="tight")
    plt.close(fig)


def save_scatter(reviews: list[Review], path: Path) -> None:
    from collections import Counter

    observations = Counter((review.cocoa_percent, review.rating) for review in reviews)
    cocoa, ratings = zip(*observations)
    sizes = [8 + 4 * count ** 0.5 for count in observations.values()]
    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.scatter(cocoa, ratings, s=sizes, alpha=0.55, color=COPPER, edgecolors="none")
    ax.set(title="Процент какао и оценка шоколада", xlabel="Какао, %", ylabel="Оценка из 5")
    ax.text(0.99, 0.03, "Размер точки отражает число обзоров",
            transform=ax.transAxes, ha="right", fontsize=9)
    ax.grid(alpha=0.22)
    ax.set_axisbelow(True)
    fig.savefig(path, dpi=160, bbox_inches="tight")
    plt.close(fig)
