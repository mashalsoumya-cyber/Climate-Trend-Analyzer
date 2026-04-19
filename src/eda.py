import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def run_eda(df, figures_dir="outputs/figures", tables_dir="outputs/tables"):
    os.makedirs(figures_dir, exist_ok=True)
    os.makedirs(tables_dir, exist_ok=True)

    # Summary statistics
    summary = df.describe(include="all")
    summary.to_csv(os.path.join(tables_dir, "summary_statistics.csv"))

    # Temperature trend
    plt.figure(figsize=(12, 6))
    plt.plot(df["date"], df["temperature_c"])
    plt.title("Temperature Trend Over Time")
    plt.xlabel("Date")
    plt.ylabel("Temperature (°C)")
    plt.grid(True)
    plt.tight_layout()
    plt.savefig(os.path.join(figures_dir, "temperature_trend.png"))
    plt.close()

    # Rainfall trend
    plt.figure(figsize=(12, 6))
    plt.plot(df["date"], df["rainfall_mm"])
    plt.title("Rainfall Trend Over Time")
    plt.xlabel("Date")
    plt.ylabel("Rainfall (mm)")
    plt.grid(True)
    plt.tight_layout()
    plt.savefig(os.path.join(figures_dir, "rainfall_trend.png"))
    plt.close()

    # Seasonal boxplot
    plt.figure(figsize=(10, 6))
    sns.boxplot(data=df, x="season", y="temperature_c")
    plt.title("Seasonal Temperature Distribution")
    plt.tight_layout()
    plt.savefig(os.path.join(figures_dir, "seasonal_boxplot.png"))
    plt.close()

    # Correlation heatmap
    plt.figure(figsize=(8, 6))
    sns.heatmap(df[["temperature_c", "rainfall_mm", "humidity_pct", "co2_ppm", "sea_level_mm"]].corr(),
                annot=True, cmap="coolwarm", fmt=".2f")
    plt.title("Climate Variable Correlation Heatmap")
    plt.tight_layout()
    plt.savefig(os.path.join(figures_dir, "correlation_heatmap.png"))
    plt.close()

    print("EDA completed. Charts and summary statistics saved.")