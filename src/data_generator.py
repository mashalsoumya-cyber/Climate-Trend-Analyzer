import os
import numpy as np
import pandas as pd

def generate_climate_data(output_path="data/raw/climate_data.csv", start_date="2000-01-01", end_date="2024-12-01"):
    """
    Generate synthetic monthly climate data with:
    - Temperature trend
    - Rainfall seasonality
    - Humidity pattern
    - CO2 growth
    - Sea level rise
    """
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    dates = pd.date_range(start=start_date, end=end_date, freq="MS")
    n = len(dates)

    np.random.seed(42)

    years_passed = np.arange(n) / 12

    # Temperature: base + warming trend + seasonality + noise
    temperature = (
        24
        + 0.03 * years_passed * 12 / 12
        + 4 * np.sin(2 * np.pi * np.arange(n) / 12)
        + np.random.normal(0, 0.8, n)
    )

    # Rainfall: seasonality + some noise
    rainfall = (
        100
        + 80 * np.sin(2 * np.pi * (np.arange(n) - 5) / 12)
        + np.random.normal(0, 20, n)
    )
    rainfall = np.clip(rainfall, 0, None)

    # Humidity
    humidity = (
        65
        + 10 * np.sin(2 * np.pi * (np.arange(n) - 4) / 12)
        + np.random.normal(0, 4, n)
    )
    humidity = np.clip(humidity, 30, 95)

    # CO2 steadily rising
    co2 = 370 + 2.4 * years_passed + np.random.normal(0, 1.5, n)

    # Sea level slowly rising
    sea_level = 0 + 3.2 * years_passed + np.random.normal(0, 2, n)

    df = pd.DataFrame({
        "date": dates,
        "temperature_c": temperature.round(2),
        "rainfall_mm": rainfall.round(2),
        "humidity_pct": humidity.round(2),
        "co2_ppm": co2.round(2),
        "sea_level_mm": sea_level.round(2)
    })

    # Inject some anomalies
    anomaly_indices = np.random.choice(df.index, size=8, replace=False)
    df.loc[anomaly_indices[:4], "temperature_c"] += np.random.uniform(4, 7, 4)
    df.loc[anomaly_indices[4:], "rainfall_mm"] += np.random.uniform(100, 180, 4)

    # Inject some missing values
    missing_indices = np.random.choice(df.index, size=10, replace=False)
    df.loc[missing_indices[:3], "temperature_c"] = np.nan
    df.loc[missing_indices[3:6], "rainfall_mm"] = np.nan
    df.loc[missing_indices[6:8], "humidity_pct"] = np.nan
    df.loc[missing_indices[8:], "co2_ppm"] = np.nan

    df.to_csv(output_path, index=False)
    print(f"Climate dataset generated at: {output_path}")
    return df