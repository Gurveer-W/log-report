import json
from pathlib import Path

REPORT = Path("/app/report.json")


def _load():
    return json.loads(REPORT.read_text())


def test_report_is_valid_json_object():
    """Criterion 1: /app/report.json exists and is a single JSON object whose
    keys are exactly total_requests, unique_ips, and top_path."""
    assert REPORT.exists(), "no /app/report.json found"
    data = _load()
    assert isinstance(data, dict), "report.json is not a JSON object"
    assert set(data.keys()) == {"total_requests", "unique_ips", "top_path"}, (
        f"keys must be exactly total_requests, unique_ips, top_path; got {sorted(data.keys())}"
    )


def test_total_requests():
    """Criterion 2: total_requests equals the number of request lines in /app/access.log."""
    assert _load()["total_requests"] == 6


def test_unique_ips():
    """Criterion 3: unique_ips equals the number of distinct client IP addresses in the log."""
    assert _load()["unique_ips"] == 3


def test_top_path():
    """Criterion 4: top_path equals the request path that appears most frequently in the log."""
    assert _load()["top_path"] == "/index.html"
