"""
anomaly_detector.py
Simple anomaly detection for sensor values.
"""
import pandas as pd

def detect_anomalies(df: pd.DataFrame):
    """
    Flag anomalies based on simple rules:
    - gas > 6.0
    - smoke > 7.0
    - water leak == 1
    - temperature < 15 or > 38
    - humidity < 15 or > 90
    """
    anomalies = df[
        ((df["device"] == "gas_sensor") & (df["value"] > 6.0)) |
        ((df["device"] == "smoke_sensor") & (df["value"] > 7.0)) |
        ((df["device"] == "water_leak_sensor") & (df["value"] == 1)) |
        ((df["device"] == "temperature_sensor") & ((df["value"] < 15) | (df["value"] > 38))) |
        ((df["device"] == "humidity_sensor") & ((df["value"] < 15) | (df["value"] > 90)))
    ].copy()

    anomalies["anomaly_flag"] = True
    return anomalies