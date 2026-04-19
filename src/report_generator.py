import os

def generate_report(trend_summary, anomalies, report_path="reports/summary_report.txt"):
    os.makedirs(os.path.dirname(report_path), exist_ok=True)

    report_lines = []
    report_lines.append("CLIMATE TREND ANALYZER - SUMMARY REPORT")
    report_lines.append("=" * 50)
    report_lines.append("")
    report_lines.append(f"Temperature slope per month: {trend_summary['temperature_slope_per_month']:.4f}")
    report_lines.append(f"Average temperature in first year: {trend_summary['avg_temperature_first_year']:.2f} °C")
    report_lines.append(f"Average temperature in last year: {trend_summary['avg_temperature_last_year']:.2f} °C")
    report_lines.append(f"Total anomalies detected: {len(anomalies)}")
    report_lines.append("")

    if trend_summary['avg_temperature_last_year'] > trend_summary['avg_temperature_first_year']:
        report_lines.append("Insight: The dataset shows an overall warming trend over time.")
    else:
        report_lines.append("Insight: No clear warming trend is observed in the dataset.")

    if len(anomalies) > 0:
        report_lines.append("Insight: There are unusual temperature/rainfall events that may indicate climate anomalies.")
    else:
        report_lines.append("Insight: No major anomalies detected.")

    with open(report_path, "w", encoding="utf-8") as f:
        f.write("\n".join(report_lines))

    print(f"Report generated at: {report_path}")