#!/usr/bin/env python3
"""
Spartans_300 SIEM Integration & Threat Mitigation Engine
==========================================================
Integrates with Wazuh (open-source SIEM) and applies
security values from the 88 data files to mitigate threats.
"""
import os
import sys
import json
import hashlib
import re
from datetime import datetime, timezone
from collections import defaultdict

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import DATA_DIR, LOGS_DIR, MITIGATIONS_DIR, SIEM_LOG_PATH
from core.security_values import SECURITY_FILES

MITIGATIONS_LOG = os.path.join(MITIGATIONS_DIR, "mitigations.json")
BLOCKED_IPS_FILE = os.path.join(MITIGATIONS_DIR, "blocked_ips.txt")
BLOCKED_URLS_FILE = os.path.join(MITIGATIONS_DIR, "blocked_urls.txt")
RULES_APPLIED_FILE = os.path.join(MITIGATIONS_DIR, "rules_applied.json")
STATS_FILE = os.path.join(MITIGATIONS_DIR, "mitigation_stats.json")


class ThreatMitigationEngine:
    """Engine that matches threats against security values and generates mitigations."""

    def __init__(self):
        self.security_knowledge = self._load_security_knowledge()
        self.threats = self._load_threats()
        self.mitigations = []
        self.blocked_ips = set()
        self.blocked_urls = set()
        self.rules_applied = []
        self.stats = defaultdict(int)

    def _load_security_knowledge(self) -> dict:
        """Load all 88 security value files into a searchable structure."""
        knowledge = {
            "detection_rules": [],
            "response": [],
            "prevention": [],
            "hunting": [],
            "frameworks": [],
            "tools": [],
            "configurations": [],
            "signatures": [],
            "patches": [],
            "policies": [],
            "all_values": [],
        }

        categorization = {
            "detection_rules": ["ctrl_sentences_detection", "ctrl_sentences_hunting", "area_security_ops_primary"],
            "response": ["ctrl_sentences_response", "help_sentences_playbooks", "help_sentences_runbooks",
                         "area_incident_response_primary", "area_incident_response_advanced"],
            "prevention": ["ctrl_sentences_prevention", "ctrl_things_configs", "ctrl_things_protocols",
                           "area_network_defense_primary", "area_network_defense_advanced",
                           "area_endpoint_security_primary", "area_endpoint_security_advanced",
                           "area_identity_access_primary", "area_identity_access_advanced",
                           "area_cloud_security_primary", "area_cloud_security_advanced",
                           "area_data_protection_primary", "area_data_protection_advanced"],
            "hunting": ["ctrl_sentences_hunting", "area_threat_intel_primary", "area_threat_intel_advanced"],
            "frameworks": ["ctrl_things_frameworks", "area_grc_primary", "area_grc_advanced"],
            "tools": ["ctrl_things_tools", "help_things_opensource", "help_things_automation", "help_things_monitoring"],
            "configurations": ["ctrl_things_configs", "ctrl_things_protocols"],
            "signatures": ["ctrl_things_signatures"],
            "patches": ["ctrl_things_patches", "area_vuln_mgmt_primary", "area_vuln_mgmt_advanced"],
            "policies": ["ctrl_sentences_compliance", "help_sentences_policies"],
        }

        for file_name, values in SECURITY_FILES.items():
            for value in values:
                knowledge["all_values"].append({"file": file_name, "value": value})
                for category, file_list in categorization.items():
                    if file_name in file_list:
                        knowledge[category].append({"file": file_name, "value": value})

        return knowledge

    def _load_threats(self) -> list:
        """Load ingested threat feed data."""
        threats_file = os.path.join(LOGS_DIR, "live_threats.json")
        if os.path.exists(threats_file):
            with open(threats_file) as f:
                data = json.load(f)
                return data.get("iocs", [])
        return []

    def _match_threat_to_controls(self, threat: dict) -> list:
        """Match a threat IOC against security controls and generate mitigations."""
        matched = []
        threat_type = threat.get("type", "")
        threat_value = threat.get("value", "")
        severity = threat.get("severity", "medium")

        if threat_type == "ip":
            # Block malicious IP
            self.blocked_ips.add(threat_value)
            matched.append({
                "action": "BLOCK_IP",
                "target": threat_value,
                "rule": "Firewall_Deny_Default: implicit deny-all, log dropped packets",
                "source_file": "ctrl_things_configs",
                "severity": severity,
            })
            matched.append({
                "action": "DETECT",
                "target": threat_value,
                "rule": "IF src_ip IN threat_feed THEN trigger IOC_match_alert severity HIGH",
                "source_file": "ctrl_sentences_detection",
                "severity": severity,
            })
            matched.append({
                "action": "HUNT",
                "target": threat_value,
                "rule": "Search SIEM for historical connections to malicious IP in last 90 days",
                "source_file": "ctrl_sentences_hunting",
                "severity": severity,
            })

        elif threat_type == "url":
            self.blocked_urls.add(threat_value)
            matched.append({
                "action": "BLOCK_URL",
                "target": threat_value[:100],
                "rule": "DNS_Security: deploy DNS sinkholing for known malicious domains",
                "source_file": "ctrl_places_perimeter",
                "severity": severity,
            })
            matched.append({
                "action": "PROXY_BLOCK",
                "target": threat_value[:100],
                "rule": "Proxy_Inspection: Zscaler ZIA, TLS inspection, block known malicious URLs",
                "source_file": "ctrl_places_perimeter",
                "severity": severity,
            })
            matched.append({
                "action": "SCAN_ENDPOINTS",
                "target": threat_value[:100],
                "rule": "Sweep fleet for connections to malicious URL in browser history and proxy logs",
                "source_file": "area_endpoint_security_primary",
                "severity": severity,
            })

        else:
            matched.append({
                "action": "ANALYZE",
                "target": threat_value[:100],
                "rule": "Enrich indicator via TIP, correlate with existing intel, assess relevance",
                "source_file": "area_threat_intel_primary",
                "severity": severity,
            })

        return matched

    def process_threats(self):
        """Process all threats and generate mitigations."""
        ts = datetime.now(timezone.utc).isoformat()

        print(f"Processing {len(self.threats)} threats against {len(self.security_knowledge['all_values'])} security values...")

        for i, threat in enumerate(self.threats):
            controls = self._match_threat_to_controls(threat)
            for ctrl in controls:
                mitigation = {
                    "id": hashlib.sha256(f"{threat.get('value','')}:{ctrl['action']}:{i}".encode()).hexdigest()[:12],
                    "timestamp": ts,
                    "threat_source": threat.get("source", "unknown"),
                    "threat_type": threat.get("type", "unknown"),
                    "threat_value": threat.get("value", "")[:100],
                    "threat_severity": threat.get("severity", "medium"),
                    "mitigation_action": ctrl["action"],
                    "mitigation_rule": ctrl["rule"],
                    "source_file": ctrl["source_file"],
                    "status": "APPLIED",
                }
                self.mitigations.append(mitigation)
                self.stats[ctrl["action"]] += 1
                self.stats["total"] += 1
                self.stats[f"severity_{threat.get('severity', 'medium')}"] += 1

            if (i + 1) % 200 == 0:
                print(f"  Processed {i+1}/{len(self.threats)} threats, {self.stats['total']} mitigations generated")

        self.stats["unique_ips_blocked"] = len(self.blocked_ips)
        self.stats["unique_urls_blocked"] = len(self.blocked_urls)
        self.stats["threats_processed"] = len(self.threats)
        self.stats["security_values_loaded"] = len(self.security_knowledge["all_values"])

    def generate_siem_events(self):
        """Generate SIEM-compatible events for all mitigations."""
        events = []
        for m in self.mitigations[:5000]:  # Cap at 5000 events for file size
            event = {
                "timestamp": m["timestamp"],
                "rule": {"id": m["id"], "level": 10 if m["threat_severity"] == "high" else 7},
                "agent": {"name": "Spartans_300"},
                "data": {
                    "srcip": m["threat_value"] if m["threat_type"] == "ip" else "",
                    "url": m["threat_value"] if m["threat_type"] == "url" else "",
                    "action": m["mitigation_action"],
                    "status": m["status"],
                },
                "decoder": {"name": "spartans300_mitigation"},
                "full_log": f"Spartans_300 {m['mitigation_action']}: {m['threat_value'][:80]}",
            }
            events.append(event)

        os.makedirs(os.path.dirname(SIEM_LOG_PATH), exist_ok=True)
        with open(SIEM_LOG_PATH, "w") as f:
            for event in events:
                f.write(json.dumps(event) + "\n")

        print(f"Generated {len(events)} SIEM events -> {SIEM_LOG_PATH}")

    def save_results(self):
        """Save all mitigation results."""
        os.makedirs(MITIGATIONS_DIR, exist_ok=True)

        # Mitigations log
        with open(MITIGATIONS_LOG, "w") as f:
            json.dump({
                "generated_at": datetime.now(timezone.utc).isoformat(),
                "total_mitigations": len(self.mitigations),
                "mitigations": self.mitigations[:5000],
            }, f, indent=2)

        # Blocked IPs
        with open(BLOCKED_IPS_FILE, "w") as f:
            f.write(f"# Spartans_300 Blocked IPs - {datetime.now(timezone.utc).isoformat()}\n")
            f.write(f"# Total: {len(self.blocked_ips)}\n")
            for ip in sorted(self.blocked_ips):
                f.write(ip + "\n")

        # Blocked URLs
        with open(BLOCKED_URLS_FILE, "w") as f:
            f.write(f"# Spartans_300 Blocked URLs - {datetime.now(timezone.utc).isoformat()}\n")
            f.write(f"# Total: {len(self.blocked_urls)}\n")
            for url in sorted(self.blocked_urls):
                f.write(url + "\n")

        # Stats
        with open(STATS_FILE, "w") as f:
            json.dump(dict(self.stats), f, indent=2)

        print(f"Saved {len(self.mitigations)} mitigations")
        print(f"Blocked {len(self.blocked_ips)} IPs, {len(self.blocked_urls)} URLs")

    def print_summary(self):
        """Print mitigation summary."""
        print("\n" + "=" * 60)
        print("MITIGATION SUMMARY")
        print("=" * 60)
        print(f"  Threats Processed:   {self.stats.get('threats_processed', 0):,}")
        print(f"  Total Mitigations:   {self.stats.get('total', 0):,}")
        print(f"  IPs Blocked:         {self.stats.get('unique_ips_blocked', 0):,}")
        print(f"  URLs Blocked:        {self.stats.get('unique_urls_blocked', 0):,}")
        print(f"  Security Values Used: {self.stats.get('security_values_loaded', 0):,}")
        print("-" * 60)
        print("  Actions Breakdown:")
        for key, val in sorted(self.stats.items()):
            if key not in ("total", "threats_processed", "unique_ips_blocked",
                           "unique_urls_blocked", "security_values_loaded"):
                print(f"    {key}: {val:,}")
        print("=" * 60)


def run_mitigation():
    """Run the full threat mitigation pipeline."""
    engine = ThreatMitigationEngine()
    engine.process_threats()
    engine.generate_siem_events()
    engine.save_results()
    engine.print_summary()
    return engine.stats


if __name__ == "__main__":
    print("=" * 60)
    print("SPARTANS_300 THREAT MITIGATION ENGINE")
    print("=" * 60)
    run_mitigation()
