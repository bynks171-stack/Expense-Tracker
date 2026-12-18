from pathlib import Path


class ChartGenerator:
    def save(self, month, summary, output_dir="charts"):
        if not summary["categories"]:
            raise ValueError("No expenses available to chart for this month")

        try:
            import matplotlib
            matplotlib.use("Agg")
            import matplotlib.pyplot as plt

        except ImportError as exc:
            raise RuntimeError(
                "Install chart support: "
                "py -m pip install -r requirements.txt"
            ) from exc

        destination = Path(output_dir)
        destination.mkdir(parents=True, exist_ok=True)
        path = destination / f"spending_{month}.png"
        fig, ax = plt.subplots(figsize=(9, 5))
        labels = list(summary["categories"])
        values = [float(summary["categories"][key]) for key in labels]
        ax.bar(labels, values)
        ax.set_ylabel("Spending (£)")
        ax.set_title(f"Expenses by category: {month}")
        ax.tick_params(axis="x", labelrotation=30)
        fig.tight_layout()
        fig.savefig(path, dpi=140)
        plt.close(fig)
        return path
