"""Run the analysis and regenerate all local deliverables."""

from pathlib import Path

from src.analysis import analysis_lines
from src.charts import save_by_band, save_by_year, save_histogram, save_scatter
from src.load_data import load_data
from src.numpy_analysis import numpy_lines

ROOT = Path(__file__).resolve().parent


def main() -> None:
    reviews = load_data(ROOT / "data" / "source.csv")

    results = ROOT / "results"
    results.mkdir(exist_ok=True)
    text = "\n".join(analysis_lines(reviews) + numpy_lines(reviews))
    (results / "answers.txt").write_text(text + "\n", encoding="utf-8")
    print(text)

    charts = ROOT / "charts"
    charts.mkdir(exist_ok=True)
    save_by_year(reviews, charts / "01_ratings_by_year.png")
    save_by_band(reviews, charts / "02_cocoa_bands.png")
    save_histogram(reviews, charts / "03_rating_histogram.png")
    save_scatter(reviews, charts / "04_cocoa_rating_scatter.png")


if __name__ == "__main__":
    main()
