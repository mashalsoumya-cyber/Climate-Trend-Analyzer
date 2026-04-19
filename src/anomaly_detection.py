import os
import pandas as pd

def detect_anomalies(df, output_path="outputs/tables/anomalies.csv"):
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    anomaly_df = df.copy()

    temp_mean = anomaly_df["temperature_c"].mean()
    temp_std = anomaly_df["temperature_c"].std()

    rainfall_mean = anomaly_df["rainfall_mm"].mean()
    rainfall_std = anomaly_df["rainfall_mm"].std()

    anomaly_df["temp_anomaly"] = ((anomaly_df["temperature_c"] - temp_mean).abs() > 2 * temp_std)
    anomaly_df["rainfall_anomaly"] = ((anomaly_df["rainfall_mm"] - rainfall_mean).abs() > 2 * rainfall_std)
    anomaly_df["is_anomaly"] = anomaly_df["temp_anomaly"] | anomaly_df["rainfall_anomaly"]

    anomalies = anomaly_df[anomaly_df["is_anomaly"]].copy()
    anomalies.to_csv(output_path, index=False)

    print(f"Anomalies detected and saved to: {output_path}")
    return anomaly_df, anomalies