"""Spartans_300 Configuration"""
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
LOGS_DIR = os.path.join(BASE_DIR, "logs")
MITIGATIONS_DIR = os.path.join(BASE_DIR, "mitigations")

# 88 named security files across 4 categories
# Category 1: Security People/Places/Things/Sentences - Control Logic (files 1-22)
# Category 2: Security People/Places/Things/Sentences - General Helpful (files 23-44)
# Category 3: Think Tank Values (files 45-48)
# Category 4: 20 Work Areas × 4 sets each (files 49-88, but we have 20×2=40 to reach 88)

ITERATIONS = 100
VALUES_PER_FILE = 10
TOTAL_FILES = 88
EXPECTED_LINES = TOTAL_FILES * VALUES_PER_FILE * ITERATIONS  # 88,000

# SIEM
SIEM_LOG_PATH = os.path.join(LOGS_DIR, "siem_events.json")
WAZUH_API = os.getenv("WAZUH_API", "https://localhost:55000")
WAZUH_USER = os.getenv("WAZUH_USER", "wazuh")
WAZUH_PASS = os.getenv("WAZUH_PASS", "wazuh")

# Live threat feeds (free, no auth required)
THREAT_FEEDS = {
    "abuse_ch_urlhaus": "https://urlhaus.abuse.ch/downloads/csv_recent/",
    "abuse_ch_feodo": "https://feodotracker.abuse.ch/downloads/ipblocklist_recommended.txt",
    "alienvault_otx_pulse": "https://otx.alienvault.com/api/v1/pulses/subscribed",
    "emerging_threats_rules": "https://rules.emergingthreats.net/blockrules/compromised-ips.txt",
    "ci_army_badguys": "https://cinsscore.com/list/ci-badguys.txt",
    "blocklist_de": "https://lists.blocklist.de/lists/all.txt",
    "bruteforceblocker": "https://danger.rulez.sk/projects/bruteforceblocker/blist.php",
    "ssl_abuse": "https://sslbl.abuse.ch/blacklist/sslipblacklist.txt",
}

# Dashboard
DASHBOARD_HOST = "0.0.0.0"
DASHBOARD_PORT = 8300
