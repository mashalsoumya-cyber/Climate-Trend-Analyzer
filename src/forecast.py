import os
import pandas as pd
import matplotlib.pyplot as plt
from statsmodels.tsa.arima.model import ARIMA

def forecast_temperature(df, forecast_steps=24, output_csv="outputs/tables/forecast.csv", output_plot="outputs/figures/forecast_plot.png"):
    os.makedirs(os.path.dirname(output_csv), exist_ok=True)
    os.makedirs(os.path.dirname(output_plot), exist_ok=True)

    ts = df.set_index("date")["temperature_c"].asfreq("MS")

    model = ARIMA(ts, order=(2, 1, 2))
    fitted_model = model.fit()

    forecast = fitted_model.forecast(steps=forecast_steps)

    future_dates = pd.date_range(start=ts.index[-1] + pd.DateOffset(months=1), periods=forecast_steps, freq="MS")
    forecast_df = pd.DataFrame({
        "date": future_dates,
        "forecast_temperature_c": forecast.values
    })

    forecast_df.to_csv(output_csv, index=False)

    plt.figure(figsize=(12, 6))
    plt.plot(ts.index, ts.values, label="Historical Temperature")
    plt.plot(forecast_df["date"], forecast_df["forecast_temperature_c"], label="Forecast Temperature")
    plt.title("Temperature Forecast")
    plt.xlabel("Date")
    plt.ylabel("Temperature (°C)")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.savefig(output_plot)
    plt.close()

    print(f"Forecast saved at: {output_csv}")
    return forecast_df