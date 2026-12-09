import argparse
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--input", required=True)
    p.add_argument("--out", required=True)
    args = p.parse_args()

    retail = pd.read_csv(args.input, parse_dates=["date"])
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)

    fig, axes = plt.subplots(1, 2, figsize=(10, 3), layout="constrained")
    sns.histplot(data=retail, x="orders", ax=axes[0], color="#287c85")
    axes[0].set(title="Daily order counts", xlabel="Orders/day")
    sns.scatterplot(data=retail, x="visitors", y="orders", ax=axes[1])
    axes[1].set(title="Visitors and orders", xlabel="Visitors/day", ylabel="Orders/day")

    fig.savefig(out / "dashboard.png", dpi=150)
    fig.savefig(out / "dashboard.pdf")
    print(f"Saved to {out}")

if __name__ == "__main__":
    main()