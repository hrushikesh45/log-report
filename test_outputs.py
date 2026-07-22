import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")
EXPECTED_KEYS = {"total_requests", "unique_ips", "top_path"}


def load_report():
    assert REPORT_PATH.is_file(), "missing /app/report.json"
    try:
        return json.loads(REPORT_PATH.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise AssertionError("/app/report.json is not valid JSON") from exc


def test_report_schema():
    """Success criterion 1: report path, valid JSON, exact keys, and value types."""
    report = load_report()
    assert isinstance(report, dict), "report must be a JSON object"
    assert set(report) == EXPECTED_KEYS
    assert isinstance(report["total_requests"], int) and not isinstance(report["total_requests"], bool)
    assert isinstance(report["unique_ips"], int) and not isinstance(report["unique_ips"], bool)
    assert isinstance(report["top_path"], str)


def test_total_requests():
    """Success criterion 2: total_requests counts all non-empty request lines."""
    assert load_report()["total_requests"] == 6


def test_unique_ips():
    """Success criterion 3: unique_ips counts distinct client IP addresses."""
    assert load_report()["unique_ips"] == 3


def test_top_path():
    """Success criterion 4: top_path is the most frequently requested path."""
    assert load_report()["top_path"] == "/index.html"
