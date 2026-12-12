from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd
from parser import parse_auth_log

BASE_DIR = Path(__file__).resolve().parent.parent
LOG_FILE = BASE_DIR / "data" / "sample_auth.log"
OUTPUT_DIR = BASE_DIR / "output"


def classify_severity(failures: int, duration_sec: float) -> str:
    if failures >= 5 and duration_sec <= 120:
        return "HIGH"
    if failures >= 3:
        return "MEDIUM"
    return "LOW"


def analyze_logs() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    df = parse_auth_log(LOG_FILE)

    if df.empty:
        print("No se encontraron eventos válidos en el log.")
        return

    failed = df[df["status"] == "Failed"]
    total_events = len(df)
    total_failed = len(failed)
    failure_rate = (total_failed / total_events) * 100

    print(f"Total de eventos: {total_events} | Fallos: {total_failed} ({failure_rate:.1f}%)")
    print("\nUsuarios más atacados:")
    print(failed["user"].value_counts().head(5))

    summary = (
        failed.groupby("ip")
        .agg(
            total_failures=("status", "count"),
            first_seen=("timestamp", "min"),
            last_seen=("timestamp", "max"),
            targeted_users=("user", lambda s: ", ".join(sorted(s.unique()))),
        )
        .reset_index()
    )

    summary["duration_sec"] = (
        summary["last_seen"] - summary["first_seen"]
    ).dt.total_seconds()
    summary["severity"] = summary.apply(
        lambda row: classify_severity(row["total_failures"], row["duration_sec"]),
        axis=1,
    )
    summary = summary.sort_values(by="total_failures", ascending=False)

    report_path = OUTPUT_DIR / "alerts_report.csv"
    summary.to_csv(report_path, index=False)
    print(f"\nReporte guardado en: {report_path}")

    top_ips = summary.head(10).sort_values(by="total_failures", ascending=True)
    plt.figure(figsize=(8, 4.5))
    plt.barh(top_ips["ip"], top_ips["total_failures"], color="#d9534f")
    plt.xlabel("Intentos fallidos (SSH)")
    plt.ylabel("IP de origen")
    plt.title("Top IPs con intentos fallidos de acceso")
    plt.tight_layout()

    chart_path = OUTPUT_DIR / "top_ips_chart.png"
    plt.savefig(chart_path, dpi=150)
    plt.close()
    print(f"Gráfico guardado en: {chart_path}")


if __name__ == "__main__":
    analyze_logs()
