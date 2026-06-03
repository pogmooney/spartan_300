#!/usr/bin/env python3
"""
SPARTANS_300 — Main Application Runner
=========================================
88 named security files × 10 values × 100 iterations = 88,000 lines
+ Live threat feed ingestion
+ SIEM integration & threat mitigation
+ Real-time dashboard

Usage:
    python run.py              # Run everything
    python run.py generate     # Only generate 88,000 lines
    python run.py feeds        # Only fetch threat feeds
    python run.py mitigate     # Only run mitigation engine
    python run.py dashboard    # Only start dashboard
"""
import os
import sys
import time

# Ensure we're in the right directory
os.chdir(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ".")

from config import DASHBOARD_HOST, DASHBOARD_PORT


def run_generate():
    """Step 1: Generate 88,000 lines of security data."""
    print("\n" + "=" * 60)
    print("STEP 1: GENERATING 88,000 LINES OF SECURITY DATA")
    print("=" * 60)
    from core.generator import generate_all_data
    fc, tl = generate_all_data()
    print(f"Generated {fc} files, {tl:,} lines")
    return fc, tl


def run_feeds():
    """Step 2: Ingest live threat feeds."""
    print("\n" + "=" * 60)
    print("STEP 2: INGESTING LIVE THREAT FEEDS")
    print("=" * 60)
    from feeds.threat_feeds import ingest_all_feeds
    result = ingest_all_feeds()
    return result


def run_mitigate():
    """Step 3: Run threat mitigation engine."""
    print("\n" + "=" * 60)
    print("STEP 3: RUNNING THREAT MITIGATION ENGINE")
    print("=" * 60)
    from siem.mitigation_engine import run_mitigation
    stats = run_mitigation()
    return stats


def run_dashboard():
    """Step 4: Launch dashboard."""
    print("\n" + "=" * 60)
    print("STEP 4: LAUNCHING DASHBOARD")
    print(f"  Open: http://localhost:{DASHBOARD_PORT}")
    print("=" * 60)
    from dashboard.app import app
    app.run(host=DASHBOARD_HOST, port=DASHBOARD_PORT, debug=False)


def run_all():
    """Run the complete pipeline."""
    print("=" * 70)
    print("  ⚔  SPARTANS 300 — CYBERSECURITY DEFENSE SYSTEM  ⚔")
    print("=" * 70)
    print("  88 files × 10 values × 100 iterations = 88,000 lines")
    print("  + Live threat feeds + SIEM integration + Dashboard")
    print("=" * 70)

    start = time.time()

    # Step 1: Generate data
    fc, tl = run_generate()

    # Step 2: Fetch live threats
    feed_result = run_feeds()

    # Step 3: Mitigate threats
    stats = run_mitigate()

    elapsed = time.time() - start

    print("\n" + "=" * 70)
    print("  SPARTANS 300 — DEPLOYMENT COMPLETE")
    print("=" * 70)
    print(f"  Data Generated:    {tl:,} lines across {fc} files")
    print(f"  Threats Ingested:  {feed_result.get('unique_iocs', 0):,} unique IOCs")
    print(f"  Mitigations:       {stats.get('total', 0):,} actions applied")
    print(f"  IPs Blocked:       {stats.get('unique_ips_blocked', 0):,}")
    print(f"  URLs Blocked:      {stats.get('unique_urls_blocked', 0):,}")
    print(f"  Time Elapsed:      {elapsed:.1f}s")
    print("=" * 70)
    print(f"\n  Dashboard: http://localhost:{DASHBOARD_PORT}")
    print("  Starting dashboard server...\n")

    # Step 4: Launch dashboard
    run_dashboard()


if __name__ == "__main__":
    if len(sys.argv) > 1:
        cmd = sys.argv[1].lower()
        if cmd == "generate":
            run_generate()
        elif cmd == "feeds":
            run_feeds()
        elif cmd == "mitigate":
            run_mitigate()
        elif cmd == "dashboard":
            run_dashboard()
        else:
            print(f"Unknown command: {cmd}")
            print("Usage: python run.py [generate|feeds|mitigate|dashboard]")
            sys.exit(1)
    else:
        run_all()
