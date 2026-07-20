import json
from pathlib import Path

REPORT = Path("/app/report.json")


def test_report_valid():
    """Criterion 1: /app/report.json exists and is valid JSON with the required keys."""
    assert REPORT.exists(), "no report.json found"
    data = json.loads(REPORT.read_text())
    for key in ("total_requests", "unique_ips", "top_path"):
        assert key in data, f"missing key: {key}"


def test_total_requests():
    """Criterion 2: total_requests equals the exact count of requests in the log."""
    data = json.loads(REPORT.read_text())
    assert data["total_requests"] == 6, f"expected 6, got {data['total_requests']}"


def test_unique_ips():
    """Criterion 3: unique_ips equals the exact number of distinct client IPs."""
    data = json.loads(REPORT.read_text())
    assert data["unique_ips"] == 3, f"expected 3, got {data['unique_ips']}"


def test_top_path():
    """Criterion 4: top_path equals the single most-requested URL path."""
    data = json.loads(REPORT.read_text())
    assert data["top_path"] == "/index.html", f"expected /index.html, got {data['top_path']}"
