#!/usr/bin/env python3
"""
Spartans_300 Threat Mitigation Dashboard
==========================================
Real-time dashboard showing threats mitigated, IOCs blocked,
and security posture metrics.
"""
import os
import sys
import json
from datetime import datetime, timezone
from collections import defaultdict

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

try:
    from flask import Flask, render_template, jsonify
except ImportError:
    print("Flask not installed. Install with: pip install flask")
    sys.exit(1)

from config import (
    DASHBOARD_HOST, DASHBOARD_PORT, LOGS_DIR, MITIGATIONS_DIR, DATA_DIR
)

app = Flask(__name__,
            template_folder=os.path.join(os.path.dirname(__file__), "templates"),
            static_folder=os.path.join(os.path.dirname(__file__), "static"))

MITIGATIONS_LOG = os.path.join(MITIGATIONS_DIR, "mitigations.json")
STATS_FILE = os.path.join(MITIGATIONS_DIR, "mitigation_stats.json")
THREATS_FILE = os.path.join(LOGS_DIR, "live_threats.json")
MANIFEST_FILE = os.path.join(DATA_DIR, "manifest.json")


def load_json(path: str, default=None):
    if default is None:
        default = {}
    try:
        with open(path) as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return default


@app.route("/")
def index():
    return render_template("dashboard.html")


@app.route("/api/stats")
def api_stats():
    stats = load_json(STATS_FILE)
    threats = load_json(THREATS_FILE)
    manifest = load_json(MANIFEST_FILE)

    return jsonify({
        "mitigation_stats": stats,
        "threat_feeds": {
            "feeds_queried": threats.get("feeds_queried", 0),
            "total_raw_iocs": threats.get("total_raw_iocs", 0),
            "unique_iocs": threats.get("unique_iocs", 0),
            "feed_stats": threats.get("feed_stats", {}),
        },
        "data_generation": {
            "total_files": manifest.get("total_files", 0),
            "total_lines": manifest.get("total_lines", 0),
            "expected_lines": manifest.get("expected_lines", 88000),
        },
        "last_updated": datetime.now(timezone.utc).isoformat(),
    })


@app.route("/api/mitigations")
def api_mitigations():
    data = load_json(MITIGATIONS_LOG)
    mitigations = data.get("mitigations", [])[:100]  # Latest 100
    return jsonify({"mitigations": mitigations, "total": data.get("total_mitigations", 0)})


@app.route("/api/threats")
def api_threats():
    data = load_json(THREATS_FILE)
    iocs = data.get("iocs", [])[:100]
    return jsonify({
        "iocs": iocs,
        "total": data.get("unique_iocs", 0),
        "feeds": data.get("feed_stats", {}),
    })


@app.route("/api/blocked")
def api_blocked():
    blocked_ips = []
    blocked_urls = []

    ip_file = os.path.join(MITIGATIONS_DIR, "blocked_ips.txt")
    url_file = os.path.join(MITIGATIONS_DIR, "blocked_urls.txt")

    if os.path.exists(ip_file):
        with open(ip_file) as f:
            blocked_ips = [l.strip() for l in f if l.strip() and not l.startswith("#")]

    if os.path.exists(url_file):
        with open(url_file) as f:
            blocked_urls = [l.strip() for l in f if l.strip() and not l.startswith("#")]

    return jsonify({
        "blocked_ips": len(blocked_ips),
        "blocked_urls": len(blocked_urls),
        "sample_ips": blocked_ips[:50],
        "sample_urls": blocked_urls[:50],
    })


@app.route("/api/security_values")
def api_security_values():
    """Return the 88 security file categories and their value counts."""
    manifest = load_json(MANIFEST_FILE)
    files = manifest.get("files", {})
    categories = defaultdict(list)

    for name, info in files.items():
        prefix = name.split("_")[0]
        categories[prefix].append({
            "name": name,
            "lines": info.get("lines", 0),
            "values": info.get("values", 0),
        })

    return jsonify({
        "total_files": len(files),
        "categories": dict(categories),
    })


if __name__ == "__main__":
    print("=" * 60)
    print(f"SPARTANS_300 DASHBOARD")
    print(f"  http://{DASHBOARD_HOST}:{DASHBOARD_PORT}")
    print("=" * 60)
    app.run(host=DASHBOARD_HOST, port=DASHBOARD_PORT, debug=False)
