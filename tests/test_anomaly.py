from src.anomaly import detect_telemetry_anomalies


def test_detect_telemetry_spike():
    series = [0.60, 0.62, 0.59, 0.61, 0.60, 5.0, 0.61]
    flagged = detect_telemetry_anomalies(series, z_threshold=3.0)
    assert flagged == [5]