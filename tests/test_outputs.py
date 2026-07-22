import json
from pathlib import Path

def test_total_requests_correct():
    """1. The report contains a key `total_requests` with the total number of requests."""
    assert Path("/app/report.json").exists(), "no report.json found"
    data = json.loads(Path("/app/report.json").read_text())
    assert "total_requests" in data, "total_requests key missing"
    assert data["total_requests"] == 6, f"Expected 6 total_requests, got {data['total_requests']}"

def test_unique_ips_correct():
    """2. The report contains a key `unique_ips` with the total number of unique client IP addresses."""
    assert Path("/app/report.json").exists(), "no report.json found"
    data = json.loads(Path("/app/report.json").read_text())
    assert "unique_ips" in data, "unique_ips key missing"
    assert data["unique_ips"] == 3, f"Expected 3 unique_ips, got {data['unique_ips']}"

def test_top_path_correct():
    """3. The report contains a key `top_path` with the most popular requested page path."""
    assert Path("/app/report.json").exists(), "no report.json found"
    data = json.loads(Path("/app/report.json").read_text())
    assert "top_path" in data, "top_path key missing"
    assert data["top_path"] == "/index.html", f"Expected /index.html top_path, got {data['top_path']}"
