import pandas as pd
from sklearn.linear_model import LinearRegression
import numpy as np

def analyze_trend(df):
    temp_df = df.copy()
    temp_df["time_index"] = np.arange(len(temp_df))

    X = temp_df[["time_index"]]
    y = temp_df["temperature_c"]

    model = LinearRegression()
    model.fit(X, y)

    slope = model.coef_[0]
    intercept = model.intercept_

    temp_df["temperature_trend_line"] = model.predict(X)
    temp_df["rolling_avg_temp"] = temp_df["temperature_c"].rolling(window=12).mean()

    yearly_temp = temp_df.groupby("year")["temperature_c"].mean().reset_index()

    trend_summary = {
        "temperature_slope_per_month": slope,
        "temperature_intercept": intercept,
        "avg_temperature_first_year": yearly_temp.iloc[0]["temperature_c"],
        "avg_temperature_last_year": yearly_temp.iloc[-1]["temperature_c"]
    }

    return temp_df, trend_summary