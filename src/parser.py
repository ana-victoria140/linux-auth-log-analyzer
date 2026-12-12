import re
from pathlib import Path
import pandas as pd

LOG_PATTERN = re.compile(
    r"^(\w+\s+\d+\s+\d{2}:\d{2}:\d{2})\s+\S+\s+sshd\[\d+\]:\s+"
    r"(Failed|Accepted)\s+password\s+for\s+(?:invalid user\s+)?(\S+)\s+"
    r"from\s+(\d+\.\d+\.\d+\.\d+)"
)


def parse_auth_log(log_path: str | Path, year: int = 2026) -> pd.DataFrame:
    records = []
    with open(log_path, "r", encoding="utf-8") as file:
        for line in file:
            match = LOG_PATTERN.search(line.strip())
            if match:
                raw_ts, status, user, ip = match.groups()
                records.append(
                    {
                        "timestamp": f"{year} {raw_ts}",
                        "status": status,
                        "user": user,
                        "ip": ip,
                    }
                )

    df = pd.DataFrame(records)
    if not df.empty:
        df["timestamp"] = pd.to_datetime(
            df["timestamp"], format="%Y %b %d %H:%M:%S", errors="coerce"
        )
    return df
