"""Verify /app/report.json against the four instruction.md success criteria.

Expected values are derived from the fixed /app/access.log shipped in the task
environment: 6 request lines; distinct IPs 192.168.0.1, 192.168.0.2, 10.0.0.5;
/index.html requested 3 times (the most of any path).
"""

import json
from pathlib import Path

import pytest

REPORT = Path("/app/report.json")

EXPECTED_TOTAL_REQUESTS = 6
EXPECTED_UNIQUE_IPS = 3
EXPECTED_TOP_PATH = "/index.html"


@pytest.fixture(scope="module")
def report():
    with REPORT.open() as f:
        return json.load(f)


def test_report_is_valid_json_object():
    """Success criterion 1: /app/report.json exists and is a single valid JSON object."""
    assert REPORT.exists(), "no report.json found at /app/report.json"
    with REPORT.open() as f:
        data = json.load(f)
    assert isinstance(data, dict), "report.json must contain a single JSON object"


def test_total_requests(report):
    """Success criterion 2: total_requests equals the number of request lines in the log."""
    assert report["total_requests"] == EXPECTED_TOTAL_REQUESTS


def test_unique_ips(report):
    """Success criterion 3: unique_ips equals the number of distinct client IPs in the log."""
    assert report["unique_ips"] == EXPECTED_UNIQUE_IPS


def test_top_path(report):
    """Success criterion 4: top_path is the most frequently requested path in the log."""
    assert report["top_path"] == EXPECTED_TOP_PATH
