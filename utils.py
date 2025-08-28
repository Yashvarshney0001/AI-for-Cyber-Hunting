import pandas as pd

FEATURES = [
    "duration","protocol_type","service","src_bytes","dst_bytes","flag",
    "failed_logins","hot","count","srv_count","src_ip"
]

NUMERIC_FEATURES = [
    "duration","protocol_type","service","src_bytes","dst_bytes","flag",
    "failed_logins","hot","count","srv_count"
]

def ensure_features(df: pd.DataFrame) -> pd.DataFrame:
    # Add any missing numeric features with zeros
    for col in NUMERIC_FEATURES:
        if col not in df.columns:
            df[col] = 0
    # src_ip is optional; fill if missing
    if "src_ip" not in df.columns:
        df["src_ip"] = "0.0.0.0"
    # Keep only known features and maintain order for model
    return df[[*NUMERIC_FEATURES, "src_ip"]]
