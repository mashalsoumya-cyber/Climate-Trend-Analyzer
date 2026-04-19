import os
import pandas as pd

def preprocess_data(input_path="data/raw/climate_data.csv", output_path="data/processed/climate_data_cleaned.csv"):
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    df = pd.read_csv(input_path)

    df["date"] = pd.to_datetime(df["date"])
    df = df.sort_values("date").reset_index(drop=True)

    # Fill missing values using interpolation and fallback
    numeric_cols = ["temperature_c", "rainfall_mm", "humidity_pct", "co2_ppm", "sea_level_mm"]
    df[numeric_cols] = df[numeric_cols].interpolate(method="linear")
    df[numeric_cols] = df[numeric_cols].bfill().ffill()

    # Feature engineering
    df["year"] = df["date"].dt.year
    df["month"] = df["date"].dt.month

    def get_season(month):
        if month in [12, 1, 2]:
            return "Winter"
        elif month in [3, 4, 5]:
            return "Summer"
        elif month in [6, 7, 8, 9]:
            return "Monsoon"
        return "Post-Monsoon"

    df["season"] = df["month"].apply(get_season)

    df.to_csv(output_path, index=False)
    print(f"Cleaned data saved at: {output_path}")
    return df