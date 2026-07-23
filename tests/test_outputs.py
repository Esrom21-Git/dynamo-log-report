"""Verifier for dynamo/log-report.

One test per numbered success criterion in instruction.md.
Expected values are hard-coded from the fixed access.log baked into the image.
"""

import json
from pathlib import Path
import pytest

REPORT_PATH = Path("/app/report.json")
EXPECTED_TOTAL_REQUESTS = 6
EXPECTED_UNIQUE_IPS = 3
EXPECTED_TOP_PATH = "/index.html"

@pytest.fixture(scope="module")
def report():
    assert REPORT_PATH.is_file(), f"{REPORT_PATH} does not exist"
    raw = REPORT_PATH.read_text(encoding="utf-8")
    try:
        return json.loads(raw)
    except json.JSONDecodeError as exc:
        pytest.fail(f"{REPORT_PATH} is not valid JSON: {exc}")

def test_report_shape(report):
    """Criterion 1: /app/report.json is a JSON object with exactly the keys
    total_requests, unique_ips, and top_path."""
    assert isinstance(report, dict), "report.json must contain a JSON object"
    assert set(report.keys()) == {"total_requests", "unique_ips", "top_path"}

def test_total_requests(report):
    """Criterion 2: total_requests is the integer count of non-empty log lines."""
    value = report["total_requests"]
    assert isinstance(value, int) and not isinstance(value, bool)
    assert value == EXPECTED_TOTAL_REQUESTS

def test_unique_ips(report):
    """Criterion 3: unique_ips is the integer count of distinct client IPs."""
    value = report["unique_ips"]
    assert isinstance(value, int) and not isinstance(value, bool)
    assert value == EXPECTED_UNIQUE_IPS

def test_top_path(report):
    """Criterion 4: top_path is the most-requested path, ties broken by
    ascending lexicographic order."""
    value = report["top_path"]
    assert isinstance(value, str)
    assert value == EXPECTED_TOP_PATH
