#!/usr/bin/env python3
"""
Spartans_300 Live Threat Feed Ingestion
=========================================
Pulls from free, open-source threat intelligence feeds.
No API keys required.
"""
import os
import sys
import json
import time
import hashlib
import re
from datetime import datetime, timezone
from urllib.request import urlopen, Request
from urllib.error import URLError, HTTPError

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import THREAT_FEEDS, LOGS_DIR

THREATS_FILE = os.path.join(LOGS_DIR, "live_threats.json")
FEED_CACHE = os.path.join(LOGS_DIR, "feed_cache")


def fetch_feed(name: str, url: str, timeout: int = 30) -> list:
    """Fetch and parse a threat feed, return list of IOCs."""
    iocs = []
    try:
        req = Request(url, headers={"User-Agent": "Spartans300-ThreatFeed/1.0"})
        with urlopen(req, timeout=timeout) as resp:
            raw = resp.read().decode("utf-8", errors="replace")

        # Parse based on feed type
        if "urlhaus" in name:
            for line in raw.splitlines():
                if line.startswith("#") or line.startswith('"'):
                    continue
                parts = line.split(",") if "," in line else [line]
                if len(parts) >= 3:
                    iocs.append({
                        "type": "url",
                        "value": parts[2].strip('"') if len(parts) > 2 else parts[0].strip(),
                        "source": name,
                        "severity": "high",
                    })
                if len(iocs) >= 500:
                    break

        elif "feodo" in name or "blocklist" in name or "badguys" in name or "bruteforce" in name or "sslip" in name:
            ip_pattern = re.compile(r'(\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})')
            for line in raw.splitlines():
                if line.startswith("#") or line.startswith(";") or not line.strip():
                    continue
                match = ip_pattern.search(line)
                if match:
                    iocs.append({
                        "type": "ip",
                        "value": match.group(1),
                        "source": name,
                        "severity": "high" if "feodo" in name else "medium",
                    })
                if len(iocs) >= 500:
                    break

        elif "emerging" in name or "compromised" in name:
            ip_pattern = re.compile(r'(\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})')
            for line in raw.splitlines():
                if line.startswith("#") or not line.strip():
                    continue
                match = ip_pattern.search(line)
                if match:
                    iocs.append({
                        "type": "ip",
                        "value": match.group(1),
                        "source": name,
                        "severity": "high",
                    })
                if len(iocs) >= 500:
                    break
        else:
            # Generic line-based
            for line in raw.splitlines()[:500]:
                line = line.strip()
                if line and not line.startswith("#"):
                    iocs.append({
                        "type": "indicator",
                        "value": line[:200],
                        "source": name,
                        "severity": "medium",
                    })

        print(f"  [{name}] Fetched {len(iocs)} IOCs")

    except (URLError, HTTPError, OSError) as e:
        print(f"  [{name}] WARN: {e}")
    except Exception as e:
        print(f"  [{name}] ERROR: {e}")

    return iocs


def ingest_all_feeds() -> dict:
    """Fetch all configured threat feeds and aggregate IOCs."""
    os.makedirs(FEED_CACHE, exist_ok=True)
    os.makedirs(LOGS_DIR, exist_ok=True)

    all_iocs = []
    feed_stats = {}
    ts = datetime.now(timezone.utc).isoformat()

    print(f"Ingesting {len(THREAT_FEEDS)} threat feeds...")
    for name, url in THREAT_FEEDS.items():
        iocs = fetch_feed(name, url)
        feed_stats[name] = {"count": len(iocs), "url": url}
        for ioc in iocs:
            ioc["ingested_at"] = ts
            ioc["hash"] = hashlib.sha256(
                f"{ioc['type']}:{ioc['value']}".encode()
            ).hexdigest()[:16]
        all_iocs.extend(iocs)

        # Cache per feed
        cache_path = os.path.join(FEED_CACHE, f"{name}.json")
        with open(cache_path, "w") as f:
            json.dump(iocs[:100], f, indent=2)  # Cache top 100 per feed

    # Deduplicate by value
    seen = set()
    unique_iocs = []
    for ioc in all_iocs:
        if ioc["value"] not in seen:
            seen.add(ioc["value"])
            unique_iocs.append(ioc)

    # Save aggregated threats
    result = {
        "ingested_at": ts,
        "feeds_queried": len(THREAT_FEEDS),
        "total_raw_iocs": len(all_iocs),
        "unique_iocs": len(unique_iocs),
        "feed_stats": feed_stats,
        "iocs": unique_iocs[:2000],  # Keep top 2000 for processing
    }

    with open(THREATS_FILE, "w") as f:
        json.dump(result, f, indent=2)

    print(f"\nTotal raw IOCs: {len(all_iocs):,}")
    print(f"Unique IOCs: {len(unique_iocs):,}")
    print(f"Saved to: {THREATS_FILE}")

    return result


if __name__ == "__main__":
    print("=" * 60)
    print("SPARTANS_300 LIVE THREAT FEED INGESTION")
    print("=" * 60)
    result = ingest_all_feeds()
    print("=" * 60)
    print(f"COMPLETE: {result['unique_iocs']} unique IOCs from {result['feeds_queried']} feeds")
    print("=" * 60)
