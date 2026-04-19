from src.data_generator import generate_climate_data
from src.preprocess import preprocess_data
from src.eda import run_eda
from src.trend_analysis import analyze_trend
from src.anomaly_detection import detect_anomalies
from src.forecast import forecast_temperature
from src.report_generator import generate_report

def main():
    print("Starting Climate Trend Analyzer pipeline...")

    generate_climate_data()
    df = preprocess_data()
    run_eda(df)

    trend_df, trend_summary = analyze_trend(df)
    anomaly_df, anomalies = detect_anomalies(df)
    forecast_df = forecast_temperature(df)

    generate_report(trend_summary, anomalies)

    print("\nProject executed successfully.")
    print("Check:")
    print("- data/processed/")
    print("- outputs/figures/")
    print("- outputs/tables/")
    print("- reports/")

if __name__ == "__main__":
    main()
    