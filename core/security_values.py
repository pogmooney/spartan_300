"""
88 Named Security Files × 10 Real Cybersecurity Values Each
=============================================================
Category 1 (1-22):  Security People/Places/Things/Sentences — Control Logic
Category 2 (23-44): Security People/Places/Things/Sentences — General Helpful
Category 3 (45-48): Think Tank Values (4 sets)
Category 4 (49-88): 20 Work Areas × 2 sets each (best values)
"""

# ──────────────────────────────────────────────────────────────
# CATEGORY 1: CONTROL LOGIC — Security People/Places/Things/Sentences
# ──────────────────────────────────────────────────────────────

SECURITY_FILES = {}

# -- People: Control Logic (files 1-5) --
SECURITY_FILES["ctrl_people_analysts"] = [
    "SOC_Tier1_Alert_Triage: monitor SIEM queues, classify severity, escalate P1 within 15min SLA",
    "SOC_Tier2_Incident_Handler: correlate multi-vector alerts, build attack timelines, contain lateral movement",
    "SOC_Tier3_Threat_Hunter: proactive hypothesis-driven hunts using MITRE ATT&CK TTPs across EDR telemetry",
    "CISO_Policy_Enforcer: enforce NIST CSF, ISO 27001 controls, report residual risk to board quarterly",
    "Incident_Commander: own IR playbook execution, coordinate containment-eradication-recovery phases",
    "Red_Team_Operator: simulate APT campaigns using Cobalt Strike, Mythic C2, validate detection coverage",
    "Blue_Team_Engineer: build detection rules in Sigma/YARA, tune false-positive rates below 5%",
    "Forensics_Examiner: acquire disk images with FTK Imager, analyze memory dumps with Volatility3",
    "Compliance_Auditor: validate SOC2 Type II evidence, map controls to CIS Benchmarks v8",
    "Threat_Intel_Analyst: produce finished intel from OSINT feeds, attribute campaigns to threat groups",
]

SECURITY_FILES["ctrl_people_engineers"] = [
    "IAM_Engineer: enforce least-privilege via RBAC/ABAC, rotate service account keys every 90 days",
    "Network_Security_Engineer: segment VLANs, deploy IDS/IPS signatures, maintain firewall rulebase",
    "Cloud_Security_Architect: enforce CIS AWS/Azure benchmarks, implement CSPM guardrails",
    "AppSec_Engineer: run SAST/DAST pipelines, triage CVEs, enforce secure SDLC gates",
    "DevSecOps_Engineer: embed Snyk/Trivy in CI/CD, block builds with critical vulnerabilities",
    "Cryptography_Engineer: implement TLS 1.3, manage PKI infrastructure, rotate certificates",
    "Malware_Analyst: reverse-engineer binaries with Ghidra/IDA, extract IOCs from packed samples",
    "Penetration_Tester: execute OWASP Top 10 tests, chain vulnerabilities for business-impact PoCs",
    "Security_Automation_Engineer: build SOAR playbooks, automate enrichment and containment workflows",
    "Vulnerability_Management_Lead: prioritize CVEs by EPSS score, enforce 30/60/90-day SLA patching",
]

SECURITY_FILES["ctrl_people_responders"] = [
    "Emergency_Responder: activate CIRT within 30min of confirmed breach, invoke communication plan",
    "Disaster_Recovery_Lead: execute BCP/DR failover, validate RPO/RTO targets under stress test",
    "Evidence_Custodian: maintain chain-of-custody logs, hash evidence with SHA-256 at acquisition",
    "Communications_Liaison: draft breach notifications per GDPR Article 33 within 72-hour window",
    "Legal_Counsel_Cyber: advise on data breach disclosure obligations across jurisdictions",
    "Law_Enforcement_Liaison: coordinate with FBI IC3, Europol EC3 for cybercrime investigations",
    "Tabletop_Exercise_Lead: run quarterly IR simulations, score response maturity on 1-5 scale",
    "Ransomware_Negotiator: assess decryption feasibility, coordinate with insurers on payment decisions",
    "Insider_Threat_Analyst: monitor UEBA anomalies, correlate badge access with data exfiltration signals",
    "Security_Awareness_Trainer: run phishing simulations, track click-through rates below 3% target",
]

SECURITY_FILES["ctrl_people_executives"] = [
    "VP_Security_Operations: own 24x7 SOC budget, staff 3-tier model, report MTTD/MTTR monthly",
    "Chief_Privacy_Officer: enforce CCPA/GDPR data subject rights, audit data processing agreements",
    "Security_Program_Manager: track 200+ controls across frameworks, manage GRC platform",
    "Risk_Manager: quantify cyber risk via FAIR methodology, present loss exceedance curves to board",
    "Security_Recruiter: build pipeline for cleared analysts, maintain 90-day fill-rate for SOC roles",
    "Board_Advisor_Cyber: translate CVE/TTPs into business risk language for quarterly board briefings",
    "Vendor_Risk_Manager: score third-party vendors via SIG questionnaire, monitor BitSight ratings",
    "Bug_Bounty_Program_Manager: manage HackerOne program, triage submissions, pay within 30-day SLA",
    "Data_Protection_Officer: maintain ROPA records, conduct DPIAs for new processing activities",
    "Security_Metrics_Analyst: build KPI dashboards tracking 12 CIS metrics across business units",
]

SECURITY_FILES["ctrl_people_specialists"] = [
    "OT_Security_Specialist: secure SCADA/ICS per IEC 62443, segment Purdue Model levels",
    "Mobile_Security_Analyst: enforce MDM policies, detect jailbreak/root on corporate BYOD fleet",
    "DNS_Security_Engineer: deploy DNS sinkholing, DNSSEC validation, monitor for DGA domains",
    "Zero_Trust_Architect: implement BeyondCorp model, enforce device posture checks at every access",
    "API_Security_Specialist: validate OAuth2.0 flows, detect BOLA/BFLA per OWASP API Top 10",
    "Container_Security_Engineer: scan images with Trivy, enforce PodSecurityStandards in Kubernetes",
    "Supply_Chain_Security_Analyst: verify SBOM integrity, monitor for dependency confusion attacks",
    "Wireless_Security_Analyst: detect rogue APs with WIDS, enforce WPA3-Enterprise, audit 802.1X",
    "Email_Security_Engineer: configure DMARC/DKIM/SPF, tune sandbox detonation for attachments",
    "DLP_Engineer: classify PII/PHI with regex+ML, enforce egress controls on USB/cloud/email",
]

# -- Places: Control Logic (files 6-10) --
SECURITY_FILES["ctrl_places_soc"] = [
    "SOC_Floor_East: 24x7 monitoring, 48 analyst stations, 12 display walls showing live SIEM dashboards",
    "Threat_Intel_SCIF: air-gapped analysis room, TS/SCI cleared, receives classified threat feeds",
    "Incident_War_Room: dedicated IR space with whiteboards, isolated network, direct CISO hotline",
    "Forensics_Lab: write-blockers, Faraday cages, evidence safes with dual-key access control",
    "Network_Operations_Center: co-located with SOC, monitors uptime, BGP hijack detection, DDoS scrubbing",
    "Vulnerability_Scanning_Range: isolated VLAN for authenticated scans, Nessus/Qualys appliances",
    "Red_Team_Lab: offensive tooling isolated from production, C2 infrastructure on dedicated hardware",
    "Security_Training_Center: phishing simulation terminals, CTF challenge servers, classroom seats for 40",
    "Executive_Briefing_Room: classified-capable, TEMPEST-shielded, secure video conferencing",
    "Backup_SOC_DR_Site: geographically separated, 4-hour activation SLA, replicated SIEM data",
]

SECURITY_FILES["ctrl_places_cloud"] = [
    "AWS_GovCloud_Region: FedRAMP High, ITAR compliant, isolated from commercial AWS partitions",
    "Azure_Sentinel_Workspace: centralized log analytics, KQL detection rules, automated response playbooks",
    "GCP_Chronicle_Instance: petabyte-scale security telemetry, YARA-L detection engine",
    "Private_Cloud_DMZ: dual-firewall architecture, WAF layer, API gateway with rate limiting",
    "Container_Registry_Secured: Notary-signed images, vulnerability scanning gate, pull-through cache",
    "Secrets_Vault_Cluster: HashiCorp Vault HA, auto-unseal with KMS, dynamic database credentials",
    "Certificate_Authority_HSM: FIPS 140-2 Level 3, offline root CA, online issuing CA with OCSP",
    "SIEM_Data_Lake: compressed log retention 13 months, hot/warm/cold tiering, encrypted at rest",
    "Honeypot_Network: 200 decoy systems across 15 VLANs, mimicking production services and data",
    "Zero_Trust_Policy_Engine: Opa/Gatekeeper cluster evaluating 10K+ admission requests per minute",
]

SECURITY_FILES["ctrl_places_endpoints"] = [
    "Endpoint_Fleet_Windows: 50K devices, CrowdStrike Falcon sensor, Microsoft Defender ATP",
    "Endpoint_Fleet_Linux: 12K servers, osquery + Fleet management, auditd logging to SIEM",
    "Endpoint_Fleet_MacOS: 8K devices, Jamf Pro MDM, SentinelOne EDR, FileVault2 enforced",
    "Mobile_Fleet_iOS: 15K devices, Intune MDM, per-app VPN, managed App Store distribution",
    "Mobile_Fleet_Android: 5K devices, Android Enterprise work profiles, Google Play Protect verified",
    "IoT_Device_Inventory: 30K sensors/cameras, Phosphorus xIoT, network microsegmentation",
    "POS_Terminal_Fleet: PCI DSS scope, P2PE encryption, quarterly ASV external scans",
    "ATM_Fleet_Security: EPP hardened, application whitelisting, encrypted XFS communication",
    "Kiosk_Fleet_Locked: Windows LTSB, AppLocker enforced, USB ports disabled via GPO",
    "Industrial_PLC_Fleet: Claroty/Dragos monitored, firmware integrity checks, Purdue Level 1 isolation",
]

SECURITY_FILES["ctrl_places_perimeter"] = [
    "Internet_Edge_Firewall: Palo Alto PA-7000 HA pair, Threat Prevention, WildFire sandboxing",
    "Web_Application_Firewall: Cloudflare Enterprise, OWASP CRS 4.0 ruleset, bot management",
    "Email_Security_Gateway: Proofpoint SEG, URL rewriting, attachment sandbox detonation",
    "VPN_Concentrator: GlobalProtect always-on, split-tunnel disabled, device posture HIP checks",
    "DDoS_Scrubbing_Center: Akamai Prolexic, 10Tbps capacity, BGP Flowspec mitigation",
    "DNS_Firewall: Infoblox BloxOne, RPZ feeds blocking 2M+ malicious domains daily",
    "Proxy_Inspection_Point: Zscaler ZIA, TLS inspection, DLP inline for 50K users",
    "SD_WAN_Security: Fortinet Secure SD-WAN, per-application steering with IPS inspection",
    "CASB_Cloud_Proxy: Netskope, inline DLP for SaaS, shadow IT discovery across 20K+ apps",
    "Microsegmentation_Fabric: Illumio, workload-to-workload policy enforcement, ringfence critical apps",
]

SECURITY_FILES["ctrl_places_data_centers"] = [
    "Primary_DC_Tier4: dual-power, biometric mantrap, 99.995% uptime SLA, SSAE 18 audited",
    "DR_Site_Active_Active: 500km separation, synchronous replication, RTO < 1hr, RPO < 15min",
    "Colocation_Cage: locked cabinet, dedicated cross-connects, 24x7 CCTV with 90-day retention",
    "Edge_Compute_Node: MEC site, local inference for anomaly detection, backhauled alerts to SOC",
    "Tape_Vault_OffSite: Iron Mountain, AES-256 encrypted LTO-9 tapes, quarterly restore tests",
    "HSM_Secure_Room: FIPS 140-3 modules, temperature-controlled, tamper-evident seals checked daily",
    "Network_Tap_Aggregation: Gigamon GigaVUE, full packet capture, 72hr rolling PCAP buffer",
    "Build_Server_Enclave: air-gapped CI/CD for classified builds, STIG-hardened base images",
    "Log_Collector_Farm: 50 Logstash nodes, 200TB/day ingest, Kafka buffer for burst handling",
    "Deception_Network_Segment: Attivo ThreatDefend, 500 decoys mimicking AD/DNS/file servers",
]

# -- Things: Control Logic (files 11-16) --
SECURITY_FILES["ctrl_things_tools"] = [
    "SIEM_Platform: Wazuh 4.x open-source, 100K EPS capacity, Sigma rule auto-import pipeline",
    "EDR_Platform: CrowdStrike Falcon, kernel-level telemetry, 7-day event buffer, RTR capability",
    "Vulnerability_Scanner: Tenable Nessus, 500K+ plugins, authenticated scans weekly, CVSS prioritization",
    "SOAR_Platform: Cortex XSOAR, 200+ integrations, 85 automated playbooks, 60% auto-resolved",
    "Threat_Intel_Platform: MISP, 150 feeds ingested, STIX/TAXII sharing with ISAC community",
    "Network_IDS: Suricata 7.x, ET Pro ruleset, 40Gbps inline inspection, JA3/JA4 fingerprinting",
    "Packet_Capture: Arkime (Moloch), full PCAP indexing, 30-day retention, SPI graph analysis",
    "Secrets_Manager: HashiCorp Vault Enterprise, auto-rotation, dynamic credentials, audit logging",
    "Code_Scanner: Semgrep, 3000+ rules, pre-commit hooks, CI/CD gate blocking critical findings",
    "WAF_Engine: ModSecurity v3, CRS 4.0, anomaly scoring mode threshold 5, paranoia level 2",
]

SECURITY_FILES["ctrl_things_frameworks"] = [
    "NIST_CSF_2_0: Govern-Identify-Protect-Detect-Respond-Recover functions, 106 subcategories",
    "MITRE_ATTCK_v15: 14 tactics, 201 techniques, 680 sub-techniques, mapped to 138 threat groups",
    "ISO_27001_2022: 93 controls in 4 themes, Annex A mandatory, certification audit every 3 years",
    "CIS_Controls_v8: 18 controls, 153 safeguards, IG1/IG2/IG3 implementation groups by maturity",
    "OWASP_Top_10_2021: A01-Broken Access Control through A10-SSRF, mapped to CWE entries",
    "PCI_DSS_v4_0: 12 requirements, 64 sub-requirements, customized approach validation option",
    "SOC2_Type_II: Trust Services Criteria, 12-month observation period, auditor opinion letter",
    "NIST_800_53_r5: 1189 controls across 20 families, FedRAMP baseline selection overlays",
    "Zero_Trust_Maturity_CISA: Traditional-Initial-Advanced-Optimal across 5 pillars, 3 cross-cutting",
    "FAIR_Risk_Model: quantitative risk analysis, loss event frequency × loss magnitude probability",
]

SECURITY_FILES["ctrl_things_protocols"] = [
    "TLS_1_3_Enforcement: remove CBC cipher suites, enforce AEAD only, 0-RTT disabled for safety",
    "DNSSEC_Chain: DS records at registrar, NSEC3 for zone enumeration protection, key rollover",
    "SSH_Hardening: Ed25519 keys only, MaxAuthTries 3, AllowUsers directive, certificate-based auth",
    "IPSec_VPN_IKEv2: AES-256-GCM, SHA-384, DH Group 20 (NIST P-384), PFS enabled",
    "SAML_2_0_SSO: signed assertions, encrypted NameID, 5-minute assertion validity window",
    "OAuth2_PKCE: authorization code + PKCE for public clients, token rotation, short-lived access",
    "Kerberos_Hardening: AES256-CTS-HMAC-SHA1, disable RC4, constrained delegation, PAC validation",
    "LDAPS_Enforcement: require channel binding, disable anonymous bind, audit failed authentications",
    "SNMP_v3_Only: authPriv mode, AES-256 encryption, SHA-256 auth, disable v1/v2c community strings",
    "RADIUS_TLS: RadSec over TLS 1.3, EAP-TLS mutual authentication, certificate pinning",
]

SECURITY_FILES["ctrl_things_signatures"] = [
    "YARA_Rule_APT29: detect SUNBURST backdoor DLL, magic bytes + string patterns + file size",
    "Sigma_Rule_DCSync: EventID 4662 + GUID 1131f6ad replication, exclude known DC accounts",
    "Suricata_Rule_C2_Beacon: detect Cobalt Strike default profile, JA3 hash + URI pattern match",
    "Snort_Rule_SQLi: detect UNION SELECT in HTTP params, pcre-based evasion-resistant pattern",
    "YARA_Rule_Ransomware: detect ransomware note strings, entropy > 7.5 in PE sections",
    "Sigma_Rule_Kerberoast: EventID 4769 + RC4 encryption type + non-service requesting account",
    "ClamAV_Sig_Emotet: bytecode signature matching packed loader, unpacking + string extraction",
    "YARA_Rule_Webshell: detect China Chopper/WSO patterns, base64 eval + POST parameter backdoors",
    "Sigma_Rule_PsExec: EventID 7045 + PSEXESVC service install, exclude admin workstations",
    "Suricata_Rule_DNS_Tunnel: detect high-entropy subdomain queries > 50 chars, TXT record abuse",
]

SECURITY_FILES["ctrl_things_patches"] = [
    "CVE_2024_3094_XZ_Backdoor: liblzma supply chain, CVSS 10.0, downgrade xz-utils to 5.4.x",
    "CVE_2023_44228_Log4Shell: JNDI injection, CVSS 10.0, upgrade log4j >= 2.17.1 or remove JndiLookup",
    "CVE_2024_21887_Ivanti_RCE: command injection in Connect Secure, CVSS 9.1, apply XML mitigation",
    "CVE_2023_34362_MOVEit_SQLi: SQL injection in MOVEit Transfer, CVSS 9.8, Cl0p ransomware exploited",
    "CVE_2024_1709_ScreenConnect: auth bypass, CVSS 10.0, upgrade to 23.9.8+, block TCP 8040-8043",
    "CVE_2023_27997_FortiGate_RCE: heap overflow in SSL-VPN, CVSS 9.8, upgrade FortiOS immediately",
    "CVE_2024_23108_FortiSIEM_Inj: command injection via crafted API requests, CVSS 9.8, patch to 7.1.2",
    "CVE_2023_22518_Confluence_RCE: improper authorization, CVSS 9.8, upgrade or restrict /setup/ URI",
    "CVE_2024_0012_PAN_OS_Auth: authentication bypass in management interface, CVSS 9.3, restrict mgmt access",
    "CVE_2023_4966_Citrix_Bleed: session token leak in NetScaler, CVSS 9.4, patch + invalidate sessions",
]

SECURITY_FILES["ctrl_things_configs"] = [
    "Firewall_Deny_Default: implicit deny-all at bottom, log dropped packets, review rules quarterly",
    "SELinux_Enforcing: targeted policy, no permissive domains in production, audit2allow reviewed",
    "Windows_LAPS: Local Administrator Password Solution, 30-day rotation, stored in Azure AD",
    "GPO_Credential_Guard: Virtualization-based security, isolate LSASS, prevent pass-the-hash",
    "Sysctl_Hardening: net.ipv4.conf.all.rp_filter=1, ignore ICMP redirects, disable IP forwarding",
    "Docker_Bench: no-new-privileges, read-only rootfs, drop all capabilities, add only needed",
    "K8s_NetworkPolicy: default-deny ingress/egress, explicit allow per namespace/label selector",
    "AWS_S3_Bucket_Policy: block public access, enforce SSE-KMS, require TLS, enable access logging",
    "Auditd_Rules: monitor /etc/passwd, /etc/shadow, sudo commands, module loading, time changes",
    "Sshd_Config_Hardened: PermitRootLogin no, PasswordAuthentication no, MaxSessions 2, LoginGraceTime 30",
]

# -- Sentences: Control Logic (files 17-22) --
SECURITY_FILES["ctrl_sentences_detection"] = [
    "IF event_count > 100 AND src_ip NOT IN whitelist THEN trigger brute_force_alert severity HIGH",
    "IF process_name == 'powershell' AND base64_encoded_command THEN flag for AMSI bypass attempt",
    "IF dns_query_length > 50 AND entropy > 4.5 THEN alert DNS_TUNNELING with packet capture",
    "IF failed_logins >= 5 AND timewindow < 60s THEN lock_account AND notify SOC_Tier1",
    "IF file_hash IN known_malware_iocs THEN quarantine_endpoint AND create_incident P1",
    "IF outbound_bytes > 500MB AND dest_country IN watchlist THEN flag data_exfiltration_suspect",
    "IF new_service_installed AND unsigned_binary THEN alert persistence_mechanism_detected",
    "IF lateral_movement_score > 0.8 THEN isolate_host AND initiate_threat_hunt playbook_007",
    "IF certificate_expiry < 7_days THEN alert_ops AND auto_renew_if_ACME_capable",
    "IF privileged_escalation AND non_admin_source THEN block AND alert insider_threat_team",
]

SECURITY_FILES["ctrl_sentences_response"] = [
    "ON ransomware_detected: isolate_host, snapshot_disk, notify_IR_commander, preserve_memory_dump",
    "ON phishing_confirmed: block_sender_domain, revoke_user_tokens, force_password_reset, scan_mailbox",
    "ON data_breach_confirmed: activate_CIRT, engage_legal, preserve_evidence, draft_72hr_notification",
    "ON apt_campaign_detected: engage_threat_intel, deploy_custom_IOCs, notify_ISAC, brief_CISO",
    "ON insider_threat_confirmed: disable_account, image_workstation, review_DLP_logs_90days, engage_HR",
    "ON ddos_attack_active: engage_scrubbing_center, enable_rate_limiting, notify_NOC, update_status_page",
    "ON supply_chain_compromise: audit_dependencies, scan_SBOM, isolate_affected_builds, notify_vendors",
    "ON zero_day_exploit: apply_virtual_patch, deploy_WAF_rule, restrict_attack_surface, monitor_IOCs",
    "ON credential_dump_detected: force_org_wide_password_reset, revoke_all_tokens, audit_MFA_enrollment",
    "ON cloud_misconfiguration: auto_remediate_via_CSPM, log_change, notify_cloud_security_team",
]

SECURITY_FILES["ctrl_sentences_prevention"] = [
    "ENFORCE MFA on all accounts: TOTP minimum, FIDO2 preferred, SMS fallback disabled globally",
    "ENFORCE network segmentation: microsegment databases, restrict east-west traffic by application",
    "ENFORCE patch cadence: critical 72hrs, high 7days, medium 30days, low 90days, zero-day immediate",
    "ENFORCE least privilege: quarterly access reviews, auto-revoke unused permissions after 90 days",
    "ENFORCE encryption at rest: AES-256 for databases, LUKS for Linux volumes, BitLocker for Windows",
    "ENFORCE code signing: all binaries signed with hardware-backed keys, verify at load time",
    "ENFORCE email authentication: DMARC p=reject, DKIM 2048-bit, SPF -all, ARC for forwarding",
    "ENFORCE secure defaults: disable unnecessary services, close unused ports, remove default credentials",
    "ENFORCE backup integrity: 3-2-1 rule, immutable backups, monthly restore tests, air-gapped copy",
    "ENFORCE logging completeness: all auth events, all admin actions, DNS queries, proxy logs, EDR telemetry",
]

SECURITY_FILES["ctrl_sentences_compliance"] = [
    "AUDIT GDPR Article 30: maintain records of processing activities, review DPA contracts annually",
    "AUDIT PCI DSS Req 10: log all access to cardholder data, retain 12 months, review daily",
    "AUDIT SOC2 CC6.1: restrict logical access, implement access provisioning lifecycle controls",
    "AUDIT HIPAA 164.312: implement access controls, audit controls, integrity controls, transmission security",
    "AUDIT ISO 27001 A.8: classify assets, define ownership, label information, control media handling",
    "AUDIT NIST 800-171: protect CUI in non-federal systems, 110 security requirements, self-assessment",
    "AUDIT SOX ITGC: change management, access controls, computer operations, program development",
    "AUDIT FedRAMP Moderate: 325 controls, 3PAO assessment, monthly ConMon, annual reassessment",
    "AUDIT CCPA 1798.150: reasonable security procedures, breach notification, consumer rights fulfillment",
    "AUDIT CMMC Level 2: 110 practices aligned to NIST 800-171, C3PAO certification assessment",
]

SECURITY_FILES["ctrl_sentences_hunting"] = [
    "HUNT hypothesis: APT group using living-off-the-land binaries for persistence — scan for LOLBin execution chains",
    "HUNT hypothesis: DNS beaconing to DGA domains — analyze DNS query patterns for periodicity and entropy",
    "HUNT hypothesis: golden ticket usage — search for TGT with abnormal lifetime > 10hrs",
    "HUNT hypothesis: data staging before exfiltration — find large archive creation on non-admin endpoints",
    "HUNT hypothesis: lateral movement via WMI — correlate WMI process creation events across hosts",
    "HUNT hypothesis: cloud credential abuse — search for API calls from anomalous geolocations",
    "HUNT hypothesis: supply chain implant — compare running binary hashes against known-good SBOM",
    "HUNT hypothesis: encrypted C2 over HTTPS — analyze TLS certificate anomalies and JA4 fingerprints",
    "HUNT hypothesis: privilege escalation via token manipulation — monitor SeDebugPrivilege usage by non-admins",
    "HUNT hypothesis: email rule manipulation for BEC — audit mailbox forwarding rules created in last 30 days",
]

SECURITY_FILES["ctrl_sentences_metrics"] = [
    "METRIC MTTD: Mean Time to Detect — target < 24hrs, current 18hrs, trend improving 12% month-over-month",
    "METRIC MTTR: Mean Time to Respond — target < 4hrs for P1, current 2.8hrs, automated playbooks driving improvement",
    "METRIC patching_compliance: percentage of systems patched within SLA — target 95%, current 91.3%",
    "METRIC phishing_click_rate: percentage of users clicking simulated phishing — target < 3%, current 2.1%",
    "METRIC vulnerability_density: open critical CVEs per 1000 assets — target < 5, current 3.7",
    "METRIC false_positive_rate: percentage of alerts that are benign — target < 15%, current 12.4%",
    "METRIC coverage_MITRE: percentage of ATT&CK techniques with detection rules — target 80%, current 73%",
    "METRIC MFA_adoption: percentage of accounts with MFA enabled — target 100%, current 97.2%",
    "METRIC mean_dwell_time: average days attacker present before detection — target < 7, current 4.3 days",
    "METRIC incident_recurrence: percentage of incidents repeating same root cause — target < 5%, current 3.8%",
]

# ──────────────────────────────────────────────────────────────
# CATEGORY 2: GENERAL HELPFUL — Security People/Places/Things/Sentences
# ──────────────────────────────────────────────────────────────

# -- People: General Helpful (files 23-27) --
SECURITY_FILES["help_people_mentors"] = [
    "Security_Mentor_Program: pair junior analysts with seniors, 6-month rotation, weekly 1-on-1 sessions",
    "Career_Path_Security: analyst → engineer → architect → CISO, certifications at each level mapped",
    "Cross_Training_Initiative: rotate SOC staff through IR/TI/hunt teams quarterly for skill breadth",
    "Diversity_Pipeline: partner with HBCUs, WiCyS, VetsinTech for diverse security talent pipeline",
    "Knowledge_Base_Owner: maintain internal wiki with runbooks, playbooks, lessons-learned from incidents",
    "Community_Contributor: encourage BSides/DEF CON talks, open-source tool contributions, blog posts",
    "Certification_Sponsor: fund CISSP, OSCP, GCIH, CEH certifications with 90-day study-time allotment",
    "Burnout_Prevention: implement SOC shift rotation, mental health days, workload monitoring dashboards",
    "Innovation_Champion: 20% time for security tool development, annual internal hackathon competition",
    "New_Hire_Onboarding: 30-60-90 day plan with lab exercises, shadowing, first solo triage by day 45",
]

SECURITY_FILES["help_people_community"] = [
    "ISAC_Membership: join sector-specific ISAC for shared threat intel, TLP-rated indicators",
    "FIRST_Team_Member: participate in Forum of Incident Response, coordinate cross-org during incidents",
    "OWASP_Chapter_Lead: organize local meetups, contribute to projects, foster AppSec community",
    "CISA_Partnership: leverage free CISA services, vulnerability scanning, phishing assessments",
    "InfraGard_Member: FBI partnership for critical infrastructure protection, classified briefings",
    "Cyber_Range_Host: provide realistic training environments for students, professionals, military",
    "CTF_Team_Captain: build and maintain competitive CTF team, train on HackTheBox, TryHackMe",
    "Bug_Bounty_Hunter: ethical hacking through authorized programs, responsible disclosure process",
    "Security_Podcast_Host: share industry knowledge, interview practitioners, build community",
    "Open_Source_Maintainer: contribute to Suricata, YARA, Sigma, Wazuh — improve tools everyone uses",
]

SECURITY_FILES["help_people_partners"] = [
    "MSSP_Partner: managed detection and response 24x7 coverage for overflow and specialized skills",
    "Forensics_Retainer: pre-negotiate IR retainer with forensics firm, 2-hour response SLA on call",
    "Legal_Retainer: cybersecurity law firm on retainer for breach counsel, regulatory guidance",
    "Insurance_Broker: cyber insurance policy review, understand exclusions, war clauses, ransom coverage",
    "Penetration_Testing_Firm: annual external assessment, quarterly web app testing, red team biannually",
    "Security_Vendor_SE: maintain relationships with vendor SEs for rapid escalation and custom detections",
    "Academic_Research_Partner: collaborate with university labs on ML-based detection, publish jointly",
    "Threat_Intel_Sharing_Partner: bilateral IOC sharing with trusted peers, TLP:AMBER protocols",
    "Cloud_Provider_TAM: technical account manager relationship for security feature early access",
    "Regulatory_Consultant: engage for audit preparation, gap assessment, remediation guidance",
]

SECURITY_FILES["help_people_users"] = [
    "Security_Champion_Network: embed security advocates in each dev team, 10% security-focused time",
    "Executive_Awareness: quarterly board briefing with risk heatmap, real-world breach case studies",
    "Developer_Security_Training: secure coding courses, OWASP Top 10 workshop, code review mentoring",
    "Phishing_Resistant_Culture: reward reporting, gamify awareness, recognize zero-click departments",
    "Password_Manager_Rollout: enterprise password manager for all staff, SSO integration, shared vaults",
    "Secure_Remote_Work: VPN always-on, home router guidance, physical security awareness for remote",
    "Data_Classification_Training: teach staff to classify Confidential/Internal/Public, label documents",
    "Social_Engineering_Defense: teach pretexting, vishing, tailgating recognition, provide reporting channel",
    "Mobile_Security_Hygiene: OS update enforcement, app sideloading prevention, public WiFi avoidance",
    "Incident_Reporting_Culture: make reporting easy and blame-free, reward early detection by end users",
]

SECURITY_FILES["help_people_governance"] = [
    "Policy_Review_Cycle: annual review of all security policies, stakeholder sign-off, version control",
    "Risk_Appetite_Statement: board-approved risk tolerance levels per business unit, annual refresh",
    "Exception_Management: formal risk acceptance process, compensating controls documented, 90-day review",
    "Metrics_Review_Board: monthly review of KPIs/KRIs, trend analysis, resource allocation decisions",
    "Change_Advisory_Board: security representative on CAB, review all production changes for risk",
    "Architecture_Review_Board: security review gate for new systems, threat modeling requirement",
    "Data_Governance_Council: classify data assets, define retention, enforce privacy-by-design",
    "Third_Party_Risk_Committee: quarterly vendor risk reviews, continuous monitoring via SecurityScorecard",
    "Incident_Review_Board: post-incident review within 5 days, lessons-learned tracked to completion",
    "Compliance_Steering_Committee: coordinate multi-framework compliance, reduce duplicate audit burden",
]

# -- Places: General Helpful (files 28-30) --
SECURITY_FILES["help_places_training"] = [
    "Cyber_Range_Lab: realistic attack simulations, SCADA/ICS emulation, cloud environment replicas",
    "CTF_Practice_Server: Jeopardy-style challenges updated monthly, team scoreboard, writeup wiki",
    "Tabletop_Exercise_Room: scenario cards, facilitator guide, observer checklists, after-action review",
    "Red_vs_Blue_Arena: live competition environment, attack and defend simultaneously, referee scoring",
    "Malware_Analysis_Sandbox: any.run-style interactive analysis, Cuckoo sandbox, network simulation",
    "Security_Conference_Space: host local BSides, industry meetups, vendor demos, career fairs",
    "Certification_Study_Lab: practice environments for OSCP, CEH, GCIH with guided lab exercises",
    "Executive_Simulation_Center: business-impact focused scenarios, media training, crisis communication",
    "Developer_Security_Lab: vulnerable-by-design apps (DVWA, Juice Shop), fix-and-verify workflow",
    "Purple_Team_Environment: shared red/blue visibility, real-time detection gap identification",
]

SECURITY_FILES["help_places_collaboration"] = [
    "Threat_Intel_Sharing_Hub: TAXII server, MISP instance, automated IOC distribution to sensors",
    "Cross_Functional_War_Room: IT + Security + Legal + Comms, activated for major incidents",
    "Security_Innovation_Lab: prototype new detection tools, test emerging technologies, PoC development",
    "Vendor_Evaluation_Center: isolated test environment for security product bake-offs and PoCs",
    "Compliance_Document_Vault: centralized evidence repository, access-controlled, audit-trail logged",
    "Secure_Communications_Room: Signal/Wickr for sensitive discussions, no personal devices policy",
    "Incident_Triage_Station: rapid assessment desk, enrichment tool access, escalation decision tree",
    "Policy_Development_Suite: collaborative drafting, version control, stakeholder comment tracking",
    "Security_Dashboard_Wall: 6-screen display with live KPIs, threat map, alert queue, SLA timers",
    "Post_Incident_Debrief_Room: blameless retrospective space, facilitator-led, action item tracking",
]

SECURITY_FILES["help_places_recovery"] = [
    "Disaster_Recovery_Bunker: hardened facility, independent power/network, 72-hour self-sufficiency",
    "Clean_Room_Rebuild: isolated VLAN for rebuilding compromised systems from gold images",
    "Evidence_Preservation_Vault: climate-controlled, tamper-evident, chain-of-custody managed storage",
    "Business_Continuity_Center: alternate work site, pre-provisioned workstations, VPN-ready",
    "Backup_Verification_Lab: monthly restore testing, data integrity validation, DR drill environment",
    "Communication_Failover: satellite phones, out-of-band communication, pre-distributed contact lists",
    "Regulatory_Response_Center: prepared templates for breach notifications, legal review workflow",
    "Crisis_Management_Suite: executive decision space, legal counsel, PR team, regulatory liaison desks",
    "Forensic_Evidence_Lab: chain-of-custody workstations, write-blockers, hashing stations, secure storage",
    "Recovery_Staging_Area: validated clean systems queued for deployment, configuration verification",
]

# -- Things: General Helpful (files 31-36) --
SECURITY_FILES["help_things_opensource"] = [
    "Wazuh_SIEM: open-source security monitoring, XDR capabilities, file integrity, compliance dashboards",
    "Suricata_IDS: high-performance network IDS/IPS, multi-threaded, Lua scripting, JA3/JA4 support",
    "OSSEC_HIDS: host-based intrusion detection, log analysis, rootkit detection, active response",
    "TheHive_IR: incident response platform, case management, observable enrichment, Cortex integration",
    "MISP_ThreatIntel: threat intelligence sharing platform, taxonomies, galaxies, STIX/TAXII export",
    "GRR_Rapid_Response: remote live forensics, hunt across fleet, memory analysis, file collection",
    "Zeek_Network_Monitor: deep packet inspection, protocol analysis, connection logs, file extraction",
    "Velociraptor_DFIR: endpoint visibility and forensics, VQL queries, artifact collection at scale",
    "OpenVAS_Scanner: vulnerability assessment, 100K+ NVTs, compliance checks, authenticated scanning",
    "CyberChef_Analysis: data transformation recipes, decode/decompress/decrypt in the browser",
]

SECURITY_FILES["help_things_automation"] = [
    "Ansible_Security: automate hardening playbooks, CIS benchmark enforcement, patch deployment",
    "Terraform_Security: infrastructure-as-code with Sentinel policies, prevent misconfigurations",
    "Python_Security_Scripts: automate IOC enrichment, log parsing, report generation, API integrations",
    "Bash_Hardening_Scripts: automated CIS benchmark checks, system hardening, compliance validation",
    "PowerShell_Security: Windows event log analysis, AD auditing, GPO enforcement automation",
    "SOAR_Custom_Playbooks: automated triage, enrichment, containment, notification workflows",
    "CI_CD_Security_Gates: pre-commit hooks, SAST/DAST in pipeline, container scan, SBOM generation",
    "ChatOps_Security: Slack/Teams bot for alert triage, runbook execution, status updates",
    "API_Security_Testing: automated fuzzing, schema validation, authentication testing in pipeline",
    "Compliance_as_Code: InSpec/OPA policies, continuous compliance monitoring, drift detection",
]

SECURITY_FILES["help_things_monitoring"] = [
    "Prometheus_Security_Metrics: track alert volumes, response times, vulnerability counts, SLA compliance",
    "Grafana_Security_Dashboards: visualize SOC KPIs, threat trends, patching progress, risk scores",
    "ELK_Stack_Logging: centralized log management, Kibana visualizations, anomaly detection ML jobs",
    "Nagios_Infrastructure: monitor security appliance health, certificate expiry, service availability",
    "Uptime_Kuma: monitor security tool availability, webhook alerts, status page for stakeholders",
    "NetFlow_Analysis: traffic baseline, anomaly detection, bandwidth abuse, C2 communication patterns",
    "File_Integrity_Monitoring: AIDE/OSSEC tripwire, detect unauthorized changes to critical files",
    "Database_Activity_Monitor: Imperva DAM, track privileged queries, detect SQL injection attempts",
    "Cloud_Security_Posture: Prowler/ScoutSuite scanning, detect misconfigurations, auto-remediate",
    "Certificate_Transparency_Monitor: detect unauthorized certificate issuance for your domains",
]

SECURITY_FILES["help_things_standards"] = [
    "STIX_Format: Structured Threat Information Expression, cyber observables, indicators, relationships",
    "TAXII_Protocol: Trusted Automated Exchange, collection-based sharing, polling and push models",
    "CEF_Log_Format: Common Event Format, standardized syslog header, key-value extension pairs",
    "SYSLOG_RFC5424: structured data elements, facility/severity encoding, reliable transport over TLS",
    "OpenIOC_Format: Mandiant indicator format, XML-based, file/registry/network artifact description",
    "CVSS_v4_Scoring: base/temporal/environmental/supplemental metrics, vector string standardized",
    "CWE_Classification: Common Weakness Enumeration, hierarchical weakness categories, 900+ entries",
    "CPE_Naming: Common Platform Enumeration, standardized product identification for vulnerability matching",
    "ATT_CK_Navigator: visual layer for technique coverage, detection gaps, defensive prioritization",
    "VERIS_Framework: Vocabulary for Event Recording, incident classification, DBIR data collection",
]

SECURITY_FILES["help_things_intel"] = [
    "Threat_Feed_AlienVault_OTX: community-driven IOC sharing, pulse subscriptions, API integration",
    "Threat_Feed_AbuseIPDB: crowdsourced IP reputation, confidence scoring, API for automated checks",
    "Threat_Feed_VirusTotal: file/URL/IP analysis, 70+ AV engines, behavioral analysis sandboxes",
    "Threat_Feed_Shodan: internet-wide scanning, exposed service discovery, vulnerability correlation",
    "Threat_Feed_GreyNoise: internet background noise classification, benign scanner identification",
    "Threat_Feed_URLhaus: malware URL sharing, payload download, botnet C2 tracking",
    "Threat_Feed_PhishTank: community-verified phishing URLs, API access, browser plugin integration",
    "Threat_Feed_Censys: internet asset discovery, certificate transparency, exposure assessment",
    "Threat_Feed_CIRCL: passive DNS/SSL, BGP ranking, hash lookup, forensic analysis services",
    "Threat_Feed_ThreatFox: IOC sharing by abuse.ch, malware family mapping, API for automation",
]

SECURITY_FILES["help_things_best_practices"] = [
    "Defense_In_Depth: layered security controls at network, host, application, data, and user levels",
    "Assume_Breach_Mindset: design controls assuming attacker already inside, focus on detection/containment",
    "Security_By_Design: embed security requirements in architecture phase, threat model every new system",
    "Shift_Left_Security: integrate security testing early in SDLC, developer-friendly tooling",
    "Continuous_Validation: regular purple team exercises, breach simulation, control effectiveness testing",
    "Immutable_Infrastructure: rebuild don't patch, container-based deploys, infrastructure-as-code",
    "Principle_of_Least_Surprise: security controls should be intuitive, not impede legitimate work",
    "Blameless_Culture: post-incident reviews focus on systems not individuals, improve processes",
    "Threat_Informed_Defense: use ATT&CK to prioritize detections based on actual threat landscape",
    "Resilience_Over_Prevention: assume some attacks succeed, optimize for rapid detection and recovery",
]

# -- Sentences: General Helpful (files 37-44) --
SECURITY_FILES["help_sentences_awareness"] = [
    "REMIND users: verify sender email addresses carefully, hover over links before clicking, report suspicious messages",
    "REMIND users: use unique passwords for every account, enable MFA everywhere, use a password manager",
    "REMIND users: lock your workstation when away (Win+L / Ctrl+Cmd+Q), enable auto-lock after 5 minutes",
    "REMIND users: never share credentials via email or chat, use the password manager shared vault instead",
    "REMIND users: verify unexpected requests for money transfers or data via a separate communication channel",
    "REMIND users: keep software updated, enable automatic updates where possible, report update failures",
    "REMIND users: classify documents before sharing, use appropriate labels, check recipient authorization",
    "REMIND users: report lost or stolen devices immediately, enable remote wipe capability on all devices",
    "REMIND users: use VPN on public networks, avoid entering credentials on unfamiliar WiFi networks",
    "REMIND users: physical security matters — don't tailgate, challenge unknown visitors, lock sensitive areas",
]

SECURITY_FILES["help_sentences_playbooks"] = [
    "PLAYBOOK phishing_response: receive report → analyze headers → check URLs → block sender → scan mailboxes → notify users",
    "PLAYBOOK malware_containment: detect → isolate host → collect forensics → identify IOCs → sweep fleet → remediate",
    "PLAYBOOK account_compromise: disable account → revoke sessions → reset password → review logs → restore access",
    "PLAYBOOK data_exposure: identify scope → contain source → assess impact → notify privacy team → remediate → report",
    "PLAYBOOK ransomware_response: isolate segment → preserve evidence → assess backups → decide recovery → restore → harden",
    "PLAYBOOK ddos_mitigation: detect traffic spike → engage scrubbing → rate limit → block sources → scale infrastructure",
    "PLAYBOOK vulnerability_critical: receive CVE → assess exposure → test patch → deploy emergency change → verify → report",
    "PLAYBOOK insider_threat: detect anomaly → correlate UEBA → preserve evidence → engage HR/legal → investigate → remediate",
    "PLAYBOOK cloud_breach: detect unauthorized access → revoke credentials → audit CloudTrail → assess blast radius → contain",
    "PLAYBOOK third_party_breach: receive notification → assess data shared → revoke access → notify affected parties → review contract",
]

SECURITY_FILES["help_sentences_runbooks"] = [
    "RUNBOOK rotate_certificates: inventory certs → check expiry → generate CSR → submit to CA → deploy → verify → update monitoring",
    "RUNBOOK onboard_new_system: register in CMDB → vulnerability scan → harden per baseline → deploy agents → enable logging → review",
    "RUNBOOK offboard_employee: disable AD account → revoke VPN → collect devices → transfer data ownership → audit access logs",
    "RUNBOOK deploy_security_patch: test in staging → create change ticket → deploy with rollback plan → verify → close ticket",
    "RUNBOOK investigate_alert: triage severity → enrich IOCs → check SIEM context → determine true/false positive → escalate or close",
    "RUNBOOK backup_restore_test: select random backup → restore to isolated environment → verify data integrity → document results",
    "RUNBOOK firewall_rule_change: submit request → security review → peer review → implement in maintenance window → verify → document",
    "RUNBOOK incident_postmortem: schedule within 5 days → gather timeline → identify root cause → document lessons → track remediations",
    "RUNBOOK vendor_security_review: send SIG questionnaire → review responses → check certifications → score risk → approve or reject",
    "RUNBOOK security_tool_upgrade: test in lab → review release notes → backup config → upgrade in maintenance window → validate detections",
]

SECURITY_FILES["help_sentences_policies"] = [
    "POLICY acceptable_use: company resources for business purposes, limited personal use permitted, no illegal activity",
    "POLICY data_retention: PII deleted after purpose fulfilled, logs retained 13 months, legal hold overrides",
    "POLICY incident_response: all employees must report incidents within 1 hour, no independent investigation",
    "POLICY access_control: role-based access, quarterly review, manager approval required, 24-hour provisioning SLA",
    "POLICY change_management: all production changes through CAB, emergency changes require CISO approval",
    "POLICY encryption: all data encrypted at rest and in transit, key management via approved HSM/KMS only",
    "POLICY remote_work: company device required, VPN mandatory, home network security checklist, clean desk",
    "POLICY vulnerability_management: scan weekly, remediate per SLA, exceptions require risk acceptance form",
    "POLICY third_party_risk: vendors assessed before onboarding, annually thereafter, SLA for security requirements",
    "POLICY business_continuity: annual BIA, DR test biannually, critical systems RTO < 4hrs, RPO < 1hr",
]

SECURITY_FILES["help_sentences_architecture"] = [
    "DESIGN principle: implement zero trust architecture — never trust, always verify, assume breach at every layer",
    "DESIGN principle: defense in depth — multiple overlapping controls so no single failure compromises security",
    "DESIGN principle: fail secure — systems default to deny/locked state on failure, not open/permissive",
    "DESIGN principle: separation of duties — no single person can authorize, implement, and verify a change",
    "DESIGN principle: economy of mechanism — keep security designs simple, complexity is the enemy of security",
    "DESIGN principle: complete mediation — check every access request, don't cache authorization decisions",
    "DESIGN principle: least common mechanism — minimize shared resources between security domains",
    "DESIGN principle: psychological acceptability — security controls must be usable or users will bypass them",
    "DESIGN principle: open design — security should not depend on secrecy of implementation, only keys",
    "DESIGN principle: minimize attack surface — disable unused features, close unused ports, remove unused code",
]

SECURITY_FILES["help_sentences_communication"] = [
    "TEMPLATE incident_brief: 'At [TIME] we detected [THREAT] affecting [SCOPE]. Impact: [LEVEL]. Status: [CURRENT].'",
    "TEMPLATE executive_summary: 'This month: [N] incidents, [MTTD]hr detection, [MTTR]hr response, [RISK] risk posture.'",
    "TEMPLATE breach_notification: 'We discovered unauthorized access to [DATA]. [N] records affected. Actions taken: [LIST].'",
    "TEMPLATE vendor_notice: 'Security assessment identified [FINDINGS]. Remediation required by [DATE]. SLA: [TERMS].'",
    "TEMPLATE all_hands_update: 'Security awareness: [THREAT_TYPE] attacks increased [N]%. Key action: [ADVICE].'",
    "TEMPLATE board_report: 'Cyber risk score: [SCORE]/100. Key risks: [TOP3]. Investment needed: [AMOUNT] for [CAPABILITY].'",
    "TEMPLATE compliance_status: 'Framework: [NAME]. Controls assessed: [N]. Compliant: [N]. Gaps: [N]. Remediation ETA: [DATE].'",
    "TEMPLATE threat_advisory: 'CVE-[ID] affects [PRODUCT]. CVSS: [SCORE]. Exploited in wild: [Y/N]. Patch: [ACTION].'",
    "TEMPLATE change_approval: 'Change [ID]: [DESCRIPTION]. Risk: [LEVEL]. Rollback: [PLAN]. Approved by: [NAME].'",
    "TEMPLATE lesson_learned: 'Incident [ID]: Root cause was [CAUSE]. Gap in [CONTROL]. Fix: [ACTION]. Owner: [NAME]. Due: [DATE].'",
]

SECURITY_FILES["help_sentences_training"] = [
    "EXERCISE red_team: simulate APT29 TTPs against production, test detection for T1078/T1059/T1003/T1071",
    "EXERCISE tabletop: ransomware scenario — encrypted file servers, backup status unknown, media calling",
    "EXERCISE phishing_drill: craft realistic lure, measure click/report rates, debrief within 48 hours",
    "EXERCISE purple_team: red executes T1053.005 (scheduled task), blue validates Sigma detection fires",
    "EXERCISE IR_drill: simulated data breach at 2AM, test on-call rotation, communication plan, evidence collection",
    "EXERCISE CTF_internal: quarterly capture-the-flag, web/crypto/forensics/reversing categories, prizes",
    "EXERCISE business_continuity: simulate primary DC failure, execute failover, measure RTO achievement",
    "EXERCISE cloud_incident: simulate compromised AWS key, test CloudTrail detection, IAM response playbook",
    "EXERCISE social_engineering: phone-based pretexting test, measure resistance, train vulnerable teams",
    "EXERCISE supply_chain: simulate compromised npm package in CI/CD, test SBOM detection and response",
]

SECURITY_FILES["help_sentences_innovation"] = [
    "EXPLORE ML anomaly detection: train models on baseline network traffic, detect zero-day C2 patterns",
    "EXPLORE UEBA: user and entity behavior analytics for insider threat, login time/location/volume profiling",
    "EXPLORE deception technology: dynamic honeypots that adapt to attacker behavior, breadcrumb deployment",
    "EXPLORE automated red teaming: AI-driven attack simulation, continuous validation of controls",
    "EXPLORE threat hunting automation: hypothesis generation from ATT&CK, automated evidence collection",
    "EXPLORE SOAR optimization: measure playbook effectiveness, A/B test automation vs manual response",
    "EXPLORE quantum-safe cryptography: begin hybrid key exchange trials, inventory crypto dependencies",
    "EXPLORE confidential computing: SGX/TDX enclaves for sensitive data processing, attestation framework",
    "EXPLORE security mesh: distributed identity-centric security, context-aware access decisions",
    "EXPLORE attack surface management: continuous external asset discovery, shadow IT identification, risk scoring",
]

# ──────────────────────────────────────────────────────────────
# CATEGORY 3: THINK TANK VALUES (files 45-48)
# ──────────────────────────────────────────────────────────────

SECURITY_FILES["think_tank_strategy"] = [
    "STRATEGY: build security as a business enabler, not a cost center — quantify risk reduction in revenue terms",
    "STRATEGY: adopt threat-informed defense — prioritize controls based on actual adversary behavior not checklists",
    "STRATEGY: invest in people over tools — skilled analysts with basic tools outperform unskilled with expensive ones",
    "STRATEGY: measure what matters — track outcomes (breaches prevented) not outputs (alerts generated)",
    "STRATEGY: embrace transparency — share breach lessons publicly to raise collective defense across industry",
    "STRATEGY: plan for failure — resilience architecture assumes controls will be bypassed, optimizes recovery",
    "STRATEGY: secure the supply chain — map dependencies, verify integrity, monitor for compromise signals",
    "STRATEGY: democratize security knowledge — make threat intelligence actionable for non-security teams",
    "STRATEGY: automate the mundane — free analyst time for creative threat hunting and adversary emulation",
    "STRATEGY: build coalitions — industry ISACs, public-private partnerships, international cooperation against APTs",
]

SECURITY_FILES["think_tank_ethics"] = [
    "ETHICS: surveillance capabilities require proportionate oversight, judicial authorization, and sunset clauses",
    "ETHICS: vulnerability disclosure must balance public safety with responsible patch timelines",
    "ETHICS: AI in security decisions must be explainable, auditable, and include human override capability",
    "ETHICS: offensive security research serves defense when conducted within legal and ethical frameworks",
    "ETHICS: data collection for threat detection must respect privacy rights and data minimization principles",
    "ETHICS: attribution of cyber attacks requires high confidence before public accusations",
    "ETHICS: security tools must not discriminate — bias testing required for ML-based detection systems",
    "ETHICS: information sharing must protect source confidentiality and use TLP/FIRST protocols",
    "ETHICS: security professionals must report illegal activity discovered during authorized testing",
    "ETHICS: ransomware payment decisions must weigh societal impact beyond individual organizational needs",
]

SECURITY_FILES["think_tank_policy"] = [
    "POLICY_THINK: governments should incentivize security investment through tax credits and safe-harbor laws",
    "POLICY_THINK: mandatory breach notification with standardized reporting reduces systemic risk",
    "POLICY_THINK: critical infrastructure operators need minimum security standards enforced by regulation",
    "POLICY_THINK: international norms for cyberspace should prohibit attacks on healthcare and civilian systems",
    "POLICY_THINK: security clearance processes need modernization to address cyber workforce shortage",
    "POLICY_THINK: liability frameworks should hold software vendors accountable for known-vulnerability negligence",
    "POLICY_THINK: encryption must remain available without mandated backdoors — backdoors weaken everyone",
    "POLICY_THINK: cyber insurance should require minimum security controls to reduce moral hazard",
    "POLICY_THINK: open-source security tools deserve government funding as public infrastructure",
    "POLICY_THINK: election infrastructure must be classified as critical, with dedicated security resources",
]

SECURITY_FILES["think_tank_future"] = [
    "FUTURE: quantum computing will break RSA/ECC within 10 years — begin post-quantum cryptography migration now",
    "FUTURE: AI-generated deepfakes will make social engineering exponentially more effective — build verification",
    "FUTURE: autonomous systems need security-by-design — self-driving, drones, robotics expand attack surface",
    "FUTURE: 5G/6G network slicing creates new segmentation opportunities but also new lateral movement paths",
    "FUTURE: satellite internet (Starlink/Kuiper) adds new attack vectors and jurisdictional challenges",
    "FUTURE: brain-computer interfaces will introduce neurosecurity as a critical discipline",
    "FUTURE: digital identity systems must be decentralized, privacy-preserving, and revocable",
    "FUTURE: space systems cybersecurity needs dedicated frameworks — NIST/CISA space sector guidance",
    "FUTURE: climate change drives physical security failures that cascade into cyber incidents",
    "FUTURE: synthetic biology digital infrastructure needs security frameworks before mainstream adoption",
]

# ──────────────────────────────────────────────────────────────
# CATEGORY 4: 20 WORK AREAS × 2 SETS EACH (files 49-88)
# ──────────────────────────────────────────────────────────────

SECURITY_FILES["area_network_defense_primary"] = [
    "NET_DEF: deploy next-gen firewall with application-layer inspection, URL filtering, threat prevention",
    "NET_DEF: implement network segmentation using VLANs, ACLs, and microsegmentation for critical assets",
    "NET_DEF: deploy IDS/IPS with Suricata ET Pro ruleset, tuned for environment, < 1% false positive",
    "NET_DEF: enable NetFlow/IPFIX collection on all routers, analyze with SiLK for anomaly detection",
    "NET_DEF: implement 802.1X network access control, RADIUS-based authentication for all wired/wireless",
    "NET_DEF: deploy DNS security with RPZ feeds, DNSSEC validation, sinkholing known malicious domains",
    "NET_DEF: monitor BGP announcements for hijacking, implement RPKI ROV, alert on unauthorized origins",
    "NET_DEF: deploy network packet broker for full visibility, SSL/TLS inspection at network perimeter",
    "NET_DEF: implement SD-WAN with integrated security, per-application policies, encrypted tunnels",
    "NET_DEF: deploy deception technology — network honeypots that alert on any connection attempt",
]

SECURITY_FILES["area_network_defense_advanced"] = [
    "NET_ADV: implement encrypted DNS (DoH/DoT) internally while maintaining visibility via enterprise resolver",
    "NET_ADV: deploy network detection and response (NDR) with ML-based behavioral analysis",
    "NET_ADV: implement east-west traffic inspection for lateral movement detection in data center",
    "NET_ADV: deploy protocol-aware monitoring for OT/SCADA networks, Modbus/DNP3/OPC-UA inspection",
    "NET_ADV: implement network forensics with full packet capture, 72-hour retention, indexed search",
    "NET_ADV: deploy JA3/JA4 TLS fingerprinting to detect known malware and C2 communication patterns",
    "NET_ADV: implement DDoS protection with on-premise appliance and cloud scrubbing center failover",
    "NET_ADV: monitor for unauthorized wireless devices with WIDS, triangulate rogue AP locations",
    "NET_ADV: implement network time security (NTS) to prevent time-based attacks on authentication",
    "NET_ADV: deploy QUIC protocol inspection capabilities as HTTPS/3 adoption increases",
]

SECURITY_FILES["area_endpoint_security_primary"] = [
    "ENDPT: deploy EDR with kernel-level visibility, behavioral detection, and remote response capability",
    "ENDPT: enforce application whitelisting on servers, audit mode on workstations, block unsigned binaries",
    "ENDPT: implement host-based firewall rules, deny inbound by default, log blocked connections",
    "ENDPT: enable full-disk encryption on all endpoints, escrow recovery keys in MDM/AD",
    "ENDPT: deploy host-based IDS with file integrity monitoring, detect unauthorized system changes",
    "ENDPT: enforce USB device control, block mass storage, allow only approved peripherals by vendor ID",
    "ENDPT: implement exploit protection — DEP, ASLR, CFG, CET on all Windows endpoints",
    "ENDPT: deploy OS hardening baseline — CIS Level 1 for workstations, Level 2 for servers",
    "ENDPT: enable audit logging on all endpoints, forward to SIEM, retain minimum 90 days",
    "ENDPT: implement browser isolation for high-risk web browsing, sandboxed rendering engine",
]

SECURITY_FILES["area_endpoint_security_advanced"] = [
    "ENDPT_ADV: deploy memory protection — detect process injection, hollow process, reflective DLL loading",
    "ENDPT_ADV: implement firmware integrity monitoring, UEFI Secure Boot, TPM attestation verification",
    "ENDPT_ADV: deploy ransomware canary files — detect encryption behavior, auto-isolate host on trigger",
    "ENDPT_ADV: enable Credential Guard on Windows — VBS-isolated LSASS, prevent credential harvesting",
    "ENDPT_ADV: implement just-in-time admin access — elevate privileges only when needed, auto-expire",
    "ENDPT_ADV: deploy privileged access workstations (PAWs) for Tier 0 administration tasks",
    "ENDPT_ADV: monitor for living-off-the-land binaries — flag unusual LOLBin execution chains",
    "ENDPT_ADV: implement endpoint DNS logging, correlate with threat intel for C2 beacon detection",
    "ENDPT_ADV: deploy hardware security keys (FIDO2) for admin accounts, phishing-resistant MFA",
    "ENDPT_ADV: enable tamper protection on security agents, prevent unauthorized disabling",
]

SECURITY_FILES["area_identity_access_primary"] = [
    "IAM: implement centralized identity provider with SSO for all applications, SAML 2.0/OIDC",
    "IAM: enforce MFA on all accounts — FIDO2 for admins, TOTP for users, no SMS fallback",
    "IAM: implement RBAC with least privilege, map roles to job functions, review quarterly",
    "IAM: deploy privileged access management (PAM) — session recording, credential vaulting, just-in-time",
    "IAM: automate joiner-mover-leaver lifecycle, provision/deprovision within 24 hours of HR change",
    "IAM: implement conditional access policies — device compliance, location, risk score, app sensitivity",
    "IAM: enforce password policy — 16-char minimum, complexity, breached password check, no expiration",
    "IAM: deploy service account management — inventory, rotate credentials, monitor for misuse",
    "IAM: implement API authentication — OAuth2 with PKCE for public clients, mTLS for service-to-service",
    "IAM: monitor for impossible travel — flag logins from geographically impossible locations within timeframe",
]

SECURITY_FILES["area_identity_access_advanced"] = [
    "IAM_ADV: implement zero trust continuous authentication — re-verify identity at each resource access",
    "IAM_ADV: deploy UEBA for identity analytics — detect anomalous access patterns, credential abuse",
    "IAM_ADV: implement identity governance — certify access quarterly, auto-revoke unconfirmed entitlements",
    "IAM_ADV: deploy decentralized identity for external users — verifiable credentials, selective disclosure",
    "IAM_ADV: implement PAM for cloud — federated assume-role, session policies, cloud entitlement management",
    "IAM_ADV: monitor Active Directory for golden ticket, silver ticket, DCSync, DCShadow attacks",
    "IAM_ADV: implement risk-based authentication — step-up MFA for high-risk transactions dynamically",
    "IAM_ADV: deploy directory hardening — AdminSDHolder, Protected Users group, disable NTLM where possible",
    "IAM_ADV: implement machine identity management — certificate lifecycle, workload identity federation",
    "IAM_ADV: monitor for OAuth token abuse — detect consent phishing, excessive scopes, token replay",
]

SECURITY_FILES["area_cloud_security_primary"] = [
    "CLOUD: implement CSPM scanning — Prowler for AWS, ScoutSuite for multi-cloud, continuous assessment",
    "CLOUD: enforce infrastructure-as-code — Terraform with Sentinel policies, prevent drift, version control",
    "CLOUD: deploy cloud workload protection — runtime security for VMs, containers, serverless functions",
    "CLOUD: implement cloud logging — CloudTrail, Activity Log, Audit Log forwarded to central SIEM",
    "CLOUD: enforce encryption — KMS-managed keys, customer-managed where required, key rotation annually",
    "CLOUD: implement network security groups — deny-all default, explicit allow, flow logging enabled",
    "CLOUD: deploy cloud IAM hardening — no root/global admin usage, federated access, break-glass procedures",
    "CLOUD: enforce storage security — block public access, enable versioning, lifecycle policies for cost",
    "CLOUD: implement container security — image scanning in registry, admission control, runtime protection",
    "CLOUD: deploy cloud-native WAF — AWS WAF/Azure Front Door/Cloud Armor with managed rulesets",
]

SECURITY_FILES["area_cloud_security_advanced"] = [
    "CLOUD_ADV: implement CIEM — cloud infrastructure entitlement management, right-size permissions",
    "CLOUD_ADV: deploy cloud security mesh — connect security controls across multi-cloud environments",
    "CLOUD_ADV: implement serverless security — function-level IAM, cold start monitoring, dependency scanning",
    "CLOUD_ADV: deploy Kubernetes security — OPA Gatekeeper, Falco runtime, network policies, RBAC audit",
    "CLOUD_ADV: implement data security posture management — classify cloud data, monitor access patterns",
    "CLOUD_ADV: deploy cloud forensics capability — snapshot preservation, memory acquisition, log analysis",
    "CLOUD_ADV: implement GitOps security — signed commits, branch protection, pull request review gates",
    "CLOUD_ADV: monitor for cloud-native attacks — SSRF to metadata service, container escape, resource hijack",
    "CLOUD_ADV: implement multi-cloud security orchestration — unified policy engine across AWS/Azure/GCP",
    "CLOUD_ADV: deploy cloud security benchmarks — CIS for each provider, automated compliance scoring",
]

SECURITY_FILES["area_appsec_primary"] = [
    "APPSEC: implement SAST in CI/CD — Semgrep/CodeQL scanning on every pull request, block on critical",
    "APPSEC: deploy DAST — authenticated scanning against staging environment, OWASP ZAP/Burp Enterprise",
    "APPSEC: enforce secure coding standards — OWASP Secure Coding Practices, language-specific guidelines",
    "APPSEC: implement dependency scanning — Snyk/Dependabot, auto-PR for vulnerable dependencies",
    "APPSEC: deploy secret scanning — detect hardcoded credentials in repos, pre-commit hooks to prevent",
    "APPSEC: implement threat modeling — STRIDE analysis for new features, data flow diagrams, risk register",
    "APPSEC: enforce API security — input validation, rate limiting, authentication, OWASP API Top 10",
    "APPSEC: deploy container image scanning — Trivy in CI, block images with critical CVEs from registry",
    "APPSEC: implement SBOM generation — CycloneDX format, attach to build artifacts, monitor components",
    "APPSEC: enforce code review — security-focused review checklist, two approvals including security champion",
]

SECURITY_FILES["area_appsec_advanced"] = [
    "APPSEC_ADV: implement IAST — instrument runtime for real vulnerability detection during QA testing",
    "APPSEC_ADV: deploy RASP — runtime application self-protection, detect and block attacks in production",
    "APPSEC_ADV: implement fuzzing — AFL/LibFuzzer for native code, property-based testing for web apps",
    "APPSEC_ADV: deploy mobile app security — MASVS compliance, certificate pinning, root detection",
    "APPSEC_ADV: implement secure CI/CD — SLSA Level 3, provenance attestation, hermetic builds",
    "APPSEC_ADV: deploy bug bounty program — scope definition, triage SLA, researcher communication",
    "APPSEC_ADV: implement content security policy — strict CSP headers, report-uri monitoring, nonce-based",
    "APPSEC_ADV: deploy web application firewall tuning — custom rules for application-specific attacks",
    "APPSEC_ADV: implement API gateway security — OAuth token validation, schema enforcement, throttling",
    "APPSEC_ADV: monitor for prototype pollution, deserialization, template injection in JavaScript apps",
]

SECURITY_FILES["area_data_protection_primary"] = [
    "DATA: implement data classification — Confidential/Internal/Public labels, automated DLP tagging",
    "DATA: deploy DLP — endpoint, network, and cloud DLP with unified policies for PII/PHI/PCI detection",
    "DATA: enforce encryption at rest — AES-256 for databases, file systems, backups, key management via KMS",
    "DATA: enforce encryption in transit — TLS 1.3 for all services, mTLS for internal service mesh",
    "DATA: implement data masking — tokenize sensitive fields in non-production environments",
    "DATA: deploy CASB — discover shadow IT, enforce DLP in SaaS, monitor for unauthorized data sharing",
    "DATA: implement data retention policies — automated deletion after retention period, legal hold capability",
    "DATA: enforce database security — parameterized queries, stored procedure access, activity monitoring",
    "DATA: implement backup encryption — encrypt backups with separate keys, test restore monthly",
    "DATA: deploy data discovery — scan file shares, databases, cloud storage for unclassified sensitive data",
]

SECURITY_FILES["area_data_protection_advanced"] = [
    "DATA_ADV: implement privacy-enhancing technologies — differential privacy, homomorphic encryption PoCs",
    "DATA_ADV: deploy data security posture management — continuous scanning, risk scoring, remediation",
    "DATA_ADV: implement data lineage tracking — trace data from source to consumption, audit processing",
    "DATA_ADV: deploy tokenization for payment data — PCI scope reduction, vault-based detokenization",
    "DATA_ADV: implement right to erasure — automated data subject request processing, verification workflow",
    "DATA_ADV: deploy database activity monitoring — detect anomalous queries, privilege escalation, SQL injection",
    "DATA_ADV: implement confidential computing — process sensitive data in hardware enclaves, attestation",
    "DATA_ADV: deploy data loss prevention for AI — prevent sensitive data in LLM prompts, output filtering",
    "DATA_ADV: implement secure data sharing — clean rooms, anonymization pipelines, access-controlled exports",
    "DATA_ADV: monitor for data exfiltration channels — DNS tunneling, steganography, encrypted custom protocols",
]

SECURITY_FILES["area_incident_response_primary"] = [
    "IR: maintain incident response plan — reviewed biannually, approved by CISO, distributed to all responders",
    "IR: implement incident classification — P1 (critical breach) through P4 (low risk), SLA per level",
    "IR: deploy SOAR platform — automated enrichment, playbook execution, case management, metrics tracking",
    "IR: establish communication plan — internal escalation matrix, external notification templates, out-of-band comms",
    "IR: maintain forensic toolkit — write-blockers, imaging tools, memory capture, chain-of-custody forms",
    "IR: conduct tabletop exercises — quarterly, rotating scenarios, executive participation, scored outcomes",
    "IR: implement evidence preservation — legal hold process, forensic imaging SOP, encrypted secure storage",
    "IR: deploy threat intelligence integration — automated IOC correlation during triage, context enrichment",
    "IR: maintain retainer agreements — forensics firm, legal counsel, PR firm, all with 2-hour response SLA",
    "IR: implement post-incident review — 5-day turnaround, blameless format, action items tracked to closure",
]

SECURITY_FILES["area_incident_response_advanced"] = [
    "IR_ADV: deploy automated containment — isolate hosts via EDR API, block IPs at firewall, disable accounts",
    "IR_ADV: implement memory forensics — Volatility3 analysis for fileless malware, process injection evidence",
    "IR_ADV: deploy threat hunting during incidents — expand scope beyond initial IOCs, find related activity",
    "IR_ADV: implement digital forensics lab — dedicated hardware, air-gapped analysis, evidence safe",
    "IR_ADV: deploy deception during IR — deploy targeted honeypots to track attacker post-containment",
    "IR_ADV: implement ransomware response — pre-negotiation assessment, decryption feasibility, insurance coordination",
    "IR_ADV: deploy cross-border IR procedures — jurisdiction mapping, data sovereignty, MLAT coordination",
    "IR_ADV: implement supply chain IR — trace compromise through vendor dependencies, coordinated response",
    "IR_ADV: deploy IR metrics dashboard — MTTD, MTTR, containment time, recurrence rate, cost per incident",
    "IR_ADV: implement threat actor profiling — TTP mapping, campaign tracking, attribution confidence scoring",
]

SECURITY_FILES["area_vuln_mgmt_primary"] = [
    "VULN: implement continuous scanning — weekly authenticated scans, daily for internet-facing assets",
    "VULN: deploy asset inventory — CMDB integration, auto-discovery, ownership assignment, criticality rating",
    "VULN: enforce SLA patching — critical 72hrs, high 7 days, medium 30 days, low 90 days",
    "VULN: implement risk-based prioritization — EPSS + asset criticality + exploit availability scoring",
    "VULN: deploy vulnerability scanning for containers — registry scanning, running container assessment",
    "VULN: implement exception management — formal risk acceptance, compensating controls, 90-day review",
    "VULN: deploy external attack surface management — continuous internet-facing asset discovery and testing",
    "VULN: implement configuration compliance — CIS benchmark scanning, STIG validation, drift detection",
    "VULN: deploy web application scanning — authenticated DAST against all web apps quarterly",
    "VULN: implement vulnerability trending — track mean-time-to-remediate, vulnerability density over time",
]

SECURITY_FILES["area_vuln_mgmt_advanced"] = [
    "VULN_ADV: deploy exploit prediction — EPSS scoring, weaponization tracking, prioritize likely-exploited",
    "VULN_ADV: implement virtual patching — WAF/IPS rules for unpatched vulnerabilities during remediation window",
    "VULN_ADV: deploy breach and attack simulation — continuous control validation, identify detection gaps",
    "VULN_ADV: implement firmware vulnerability scanning — IoT, OT, network device firmware assessment",
    "VULN_ADV: deploy cloud vulnerability management — agentless scanning, API-based assessment, CSPM integration",
    "VULN_ADV: implement vulnerability intelligence — track threat actor exploitation trends, zero-day monitoring",
    "VULN_ADV: deploy red team validation — verify critical vulnerability exploitability in your environment",
    "VULN_ADV: implement secure-by-default configurations — golden images, hardened baselines, deviation alerts",
    "VULN_ADV: deploy certificate transparency monitoring — detect unauthorized certificate issuance",
    "VULN_ADV: implement SBOM-based vulnerability tracking — map CVEs to deployed software components",
]

SECURITY_FILES["area_security_ops_primary"] = [
    "SECOPS: operate 24x7 SOC — 3-tier staffing model, follow-the-sun or shift rotation, analyst tooling",
    "SECOPS: implement alert triage SOP — severity classification, enrichment steps, escalation criteria",
    "SECOPS: deploy SIEM with detection engineering — Sigma rules, custom analytics, behavioral baselines",
    "SECOPS: implement threat hunting program — hypothesis-driven, ATT&CK-mapped, documented findings",
    "SECOPS: deploy automation — SOAR playbooks for common alerts, auto-enrichment, auto-containment",
    "SECOPS: implement SOC metrics — MTTD, MTTR, alert-to-incident ratio, analyst utilization, false positive rate",
    "SECOPS: deploy purple teaming — monthly exercises, validate detections, close coverage gaps iteratively",
    "SECOPS: implement log management — centralized collection, parsing, normalization, 13-month retention",
    "SECOPS: deploy threat intelligence operationalization — IOC feeds automated to detection tools",
    "SECOPS: implement on-call rotation — escalation procedures, pager duty, response time SLA tracking",
]

SECURITY_FILES["area_security_ops_advanced"] = [
    "SECOPS_ADV: deploy detection-as-code — version-controlled detection rules, CI/CD for Sigma rules",
    "SECOPS_ADV: implement ATT&CK coverage mapping — visualize detection gaps, prioritize by threat landscape",
    "SECOPS_ADV: deploy ML-enhanced detection — anomaly detection for user behavior, network traffic, DNS",
    "SECOPS_ADV: implement adversary emulation — Atomic Red Team, CALDERA automated technique execution",
    "SECOPS_ADV: deploy threat hunting automation — scheduled hunts, anomaly flagging, analyst-assisted triage",
    "SECOPS_ADV: implement SOC maturity assessment — CMM model, annual evaluation, improvement roadmap",
    "SECOPS_ADV: deploy unified security operations — converge SOC, NOC, and identity operations",
    "SECOPS_ADV: implement chaos engineering for security — randomly inject failures, test detection resilience",
    "SECOPS_ADV: deploy security data lake — cost-effective long-term retention, ad-hoc query capability",
    "SECOPS_ADV: implement SOC automation metrics — track automation coverage, time saved, ROI per playbook",
]

SECURITY_FILES["area_grc_primary"] = [
    "GRC: implement governance framework — policies, standards, procedures, guidelines hierarchy documented",
    "GRC: deploy GRC platform — Archer/ServiceNow/OneTrust for control mapping, evidence, risk register",
    "GRC: implement risk assessment — annual enterprise risk assessment, business unit risk registers",
    "GRC: enforce compliance monitoring — continuous control testing, automated evidence collection",
    "GRC: implement policy lifecycle — annual review, stakeholder approval, version control, acknowledgment tracking",
    "GRC: deploy vendor risk management — SIG questionnaire, BitSight/SecurityScorecard monitoring",
    "GRC: implement control mapping — map one control to multiple frameworks, reduce duplicate audit effort",
    "GRC: enforce regulatory compliance — GDPR, CCPA, HIPAA, PCI DSS, SOX requirements tracked centrally",
    "GRC: implement risk quantification — FAIR model, loss exceedance curves, annual loss expectancy calculation",
    "GRC: deploy audit management — plan audits, track findings, manage remediation, report to board",
]

SECURITY_FILES["area_grc_advanced"] = [
    "GRC_ADV: implement continuous compliance — real-time control monitoring, automated deviations alerting",
    "GRC_ADV: deploy integrated risk management — operational, financial, strategic, cyber risk in one view",
    "GRC_ADV: implement AI governance — model risk management, bias monitoring, explainability requirements",
    "GRC_ADV: deploy regulatory change management — monitor regulatory updates, assess impact, update controls",
    "GRC_ADV: implement privacy program — DPIA automation, consent management, data subject request workflow",
    "GRC_ADV: deploy ESG cyber reporting — SEC cybersecurity disclosure rules, material incident reporting",
    "GRC_ADV: implement supply chain risk scoring — continuous monitoring, tiered vendor classification",
    "GRC_ADV: deploy control effectiveness testing — red team findings mapped to control failures, score controls",
    "GRC_ADV: implement resilience metrics — measure organizational ability to withstand and recover from attacks",
    "GRC_ADV: deploy GRC analytics — risk trend visualization, control health dashboards, board-ready reporting",
]

SECURITY_FILES["area_threat_intel_primary"] = [
    "TI: implement threat intel program — collection, analysis, dissemination lifecycle, PIR development",
    "TI: deploy TIP platform — MISP with automated feed ingestion, correlation, STIX/TAXII sharing",
    "TI: enforce IOC operationalization — automated distribution of indicators to SIEM, firewall, EDR, proxy",
    "TI: implement strategic intel — quarterly threat landscape reports for executives, risk-based prioritization",
    "TI: deploy tactical intel — TTP-based detection rules from threat group campaign analysis",
    "TI: implement OSINT collection — automated monitoring of dark web, paste sites, forums, social media",
    "TI: deploy threat intel sharing — ISAC membership, bilateral sharing with trusted partners, TLP protocols",
    "TI: implement indicator lifecycle management — age out IOCs, maintain relevance scoring, deduplicate",
    "TI: deploy threat modeling per adversary — map known threat groups to your industry, predict targeting",
    "TI: implement finished intelligence products — analyst assessments, confidence levels, dissemination tracking",
]

SECURITY_FILES["area_threat_intel_advanced"] = [
    "TI_ADV: implement adversary tracking — long-term campaign analysis, infrastructure mapping, actor profiling",
    "TI_ADV: deploy malware analysis integration — sandbox results feeding TIP, behavioral IOC extraction",
    "TI_ADV: implement diamond model analysis — adversary, capability, infrastructure, victim relationship mapping",
    "TI_ADV: deploy hunt-intel feedback loop — hunting findings improve intel, intel informs hunting hypotheses",
    "TI_ADV: implement cyber threat intelligence maturity — assess program against CREST CTI maturity model",
    "TI_ADV: deploy predictive intelligence — anticipate adversary evolution, pre-position defenses",
    "TI_ADV: implement geopolitical cyber monitoring — correlate political events with cyber threat escalation",
    "TI_ADV: deploy technical intelligence — reverse engineering, protocol analysis, cryptographic assessment",
    "TI_ADV: implement intelligence requirements management — stakeholder-driven PIR, measure satisfaction",
    "TI_ADV: deploy automated attribution — confidence-scored attribution using TTP clusters and infrastructure overlaps",
]

SECURITY_FILES["area_security_awareness_primary"] = [
    "AWARE: implement phishing simulation — monthly campaigns, progressive difficulty, targeted for high-risk roles",
    "AWARE: deploy security awareness training — annual mandatory, role-based modules, measurable completion",
    "AWARE: enforce new hire security training — within first week, cover acceptable use, reporting, MFA setup",
    "AWARE: implement executive awareness — quarterly briefings, real-world breach case studies, risk dashboards",
    "AWARE: deploy developer security training — secure coding, OWASP Top 10 labs, annual certification",
    "AWARE: implement security champion program — volunteer advocates in each team, 10% time, community of practice",
    "AWARE: deploy gamification — CTF challenges, security quizzes with rewards, department competitions",
    "AWARE: implement metrics tracking — phishing click rate, report rate, training completion, knowledge assessment",
    "AWARE: deploy just-in-time training — contextual microlearning when risky behavior detected",
    "AWARE: implement security newsletter — monthly digest, recent threats, tips, recognition for good behavior",
]

SECURITY_FILES["area_security_awareness_advanced"] = [
    "AWARE_ADV: deploy behavioral analytics — measure security behavior change over time, identify at-risk groups",
    "AWARE_ADV: implement vishing simulations — phone-based social engineering tests, measure resistance rates",
    "AWARE_ADV: deploy physical security testing — tailgating tests, USB drop tests, badge sharing detection",
    "AWARE_ADV: implement culture measurement — security culture survey, benchmark against industry peers",
    "AWARE_ADV: deploy personalized learning paths — adaptive training based on role, risk score, past performance",
    "AWARE_ADV: implement insider threat awareness — teach employees to recognize and report behavioral indicators",
    "AWARE_ADV: deploy tabletop exercises for non-security staff — business-focused scenarios, decision-making practice",
    "AWARE_ADV: implement AI-generated phishing — test resilience against AI-crafted social engineering",
    "AWARE_ADV: deploy security awareness for board — fiduciary duty awareness, liability implications, strategic risk",
    "AWARE_ADV: implement continuous assessment — periodic knowledge checks, dynamic training assignment based on gaps",
]

SECURITY_FILES["area_disaster_recovery_primary"] = [
    "DR: implement business impact analysis — identify critical systems, define RTO/RPO per system/process",
    "DR: deploy backup strategy — 3-2-1 rule, immutable backups, air-gapped copy, encryption at rest",
    "DR: enforce backup testing — monthly restore validation, quarterly full DR drill, documented results",
    "DR: implement DR site — active-passive or active-active, synchronous replication for Tier 1 systems",
    "DR: deploy communication plan — out-of-band channels, pre-distributed contact lists, satellite phones",
    "DR: implement failover automation — automated health checks, DNS failover, load balancer redirection",
    "DR: enforce documentation — system dependencies mapped, recovery procedures step-by-step, role assignments",
    "DR: deploy ransomware-resilient backups — immutable storage, offline copies, separate admin credentials",
    "DR: implement crisis management — command structure, decision authority matrix, external communication",
    "DR: enforce compliance — audit DR plans against regulatory requirements, evidence of testing",
]

SECURITY_FILES["area_disaster_recovery_advanced"] = [
    "DR_ADV: implement chaos engineering for DR — randomly fail components, verify recovery procedures work",
    "DR_ADV: deploy cloud DR automation — infrastructure-as-code recovery, cross-region failover, pilot light",
    "DR_ADV: implement cyber recovery vault — isolated network, immutable data copies, clean restore environment",
    "DR_ADV: deploy zero-trust recovery — assume compromised AD, rebuild from known-good baseline",
    "DR_ADV: implement supply chain DR — plan for cloud provider outage, SaaS unavailability, vendor failure",
    "DR_ADV: deploy automated DR testing — scheduled failover tests, measure actual vs target RTO/RPO",
    "DR_ADV: implement data integrity verification — hash-based verification of backup integrity before restore",
    "DR_ADV: deploy multi-cloud resilience — cross-cloud DR capability, avoid single provider dependency",
    "DR_ADV: implement communication resilience — multiple channels, encrypted alternatives, pre-authorized messaging",
    "DR_ADV: deploy post-recovery validation — verify no attacker persistence after restore, sweep for backdoors",
]

SECURITY_FILES["area_physical_security_primary"] = [
    "PHYS: implement access control — badge readers, biometric for sensitive areas, visitor management system",
    "PHYS: deploy CCTV monitoring — 24x7 coverage, 90-day retention, analytics for anomaly detection",
    "PHYS: enforce clean desk policy — no sensitive documents visible, locked cabinets, secure print release",
    "PHYS: implement server room security — mantrap entry, environmental monitoring, fire suppression, UPS",
    "PHYS: deploy perimeter security — fencing, lighting, intrusion detection sensors, vehicle barriers",
    "PHYS: enforce device security — cable locks, asset tags, GPS tracking for mobile equipment",
    "PHYS: implement secure disposal — crosscut shredding for paper, NIST 800-88 media sanitization, certificates",
    "PHYS: deploy environmental monitoring — temperature, humidity, water leak, power quality sensors with alerts",
    "PHYS: implement emergency procedures — evacuation plans, assembly points, emergency contacts, first aid",
    "PHYS: enforce shipping/receiving security — package inspection, delivery verification, secure loading dock",
]

SECURITY_FILES["area_physical_security_advanced"] = [
    "PHYS_ADV: deploy AI-powered video analytics — facial recognition, behavior anomaly detection, object tracking",
    "PHYS_ADV: implement TEMPEST shielding — prevent electromagnetic emanation eavesdropping on classified systems",
    "PHYS_ADV: deploy drone detection — RF sensing, radar, acoustic detection for unauthorized aerial surveillance",
    "PHYS_ADV: implement secure facility design — CPTED principles, natural surveillance, territorial reinforcement",
    "PHYS_ADV: deploy integrated physical-cyber SOC — correlate badge access with network access for insider threat",
    "PHYS_ADV: implement anti-tailgating — turnstiles, mantraps, AI-powered occupancy verification at entrances",
    "PHYS_ADV: deploy mobile device management for visitors — detect rogue devices, WiFi isolation for guests",
    "PHYS_ADV: implement executive protection — travel security intelligence, secure transportation, safe rooms",
    "PHYS_ADV: deploy counter-surveillance — bug sweeps, RF spectrum monitoring, TSCM inspections quarterly",
    "PHYS_ADV: implement critical infrastructure protection — sector-specific standards, IEC 62443, NERC CIP",
]

SECURITY_FILES["area_ot_ics_security_primary"] = [
    "OT_ICS: implement Purdue Model segmentation — separate IT/OT networks at Level 3.5 DMZ boundary",
    "OT_ICS: deploy passive network monitoring — Claroty/Dragos for asset discovery without active scanning",
    "OT_ICS: enforce change management — all PLC/RTU/HMI changes require engineering approval and backup",
    "OT_ICS: implement secure remote access — jump server with MFA, session recording, time-limited access",
    "OT_ICS: deploy protocol-aware firewalls — Modbus/DNP3/OPC-UA deep packet inspection and filtering",
    "OT_ICS: enforce firmware integrity — hash verification before deployment, signed firmware only",
    "OT_ICS: implement safety instrumented system (SIS) protection — air-gap SIS from control network",
    "OT_ICS: deploy IEC 62443 compliance — zone/conduit model, security level targeting per zone",
    "OT_ICS: enforce backup procedures — PLC program backups, configuration snapshots, tested monthly",
    "OT_ICS: implement OT-specific incident response — procedures that prioritize safety over containment",
]

SECURITY_FILES["area_ot_ics_security_advanced"] = [
    "OT_ADV: deploy deception in OT networks — honeypots mimicking PLCs, HMIs, and engineering workstations",
    "OT_ADV: implement behavioral analytics for OT — baseline process values, alert on physics-violating changes",
    "OT_ADV: deploy OT vulnerability management — asset-aware scanning that won't disrupt real-time operations",
    "OT_ADV: implement digital twin for security testing — simulate attacks against virtual plant model",
    "OT_ADV: deploy OT threat intelligence — ICS-CERT advisories, Dragos threat groups, sector-specific IOCs",
    "OT_ADV: implement NERC CIP compliance — BES Cyber Systems identification, electronic security perimeters",
    "OT_ADV: deploy OT-IT convergence security — unified SOC with OT-trained analysts, shared SIEM visibility",
    "OT_ADV: implement supply chain security for OT — verify vendor integrity, secure development lifecycle",
    "OT_ADV: deploy historian security — segment process historians, encrypt replication, access control",
    "OT_ADV: implement OT red teaming — authorized penetration testing of control systems in test environment",
]

SECURITY_FILES["area_ai_ml_security_primary"] = [
    "AI_SEC: implement model security — adversarial robustness testing, input validation, output filtering",
    "AI_SEC: deploy prompt injection defense — sanitize inputs, detect jailbreak patterns, rate-limit abuse",
    "AI_SEC: enforce training data governance — data provenance tracking, bias auditing, poisoning detection",
    "AI_SEC: implement model access control — authentication for inference endpoints, usage quotas, audit logs",
    "AI_SEC: deploy AI-specific threat modeling — ATLAS framework, identify attack vectors unique to ML systems",
    "AI_SEC: enforce model supply chain security — verify model weights integrity, scan for trojaned models",
    "AI_SEC: implement output guardrails — content filtering, hallucination detection, PII redaction in responses",
    "AI_SEC: deploy model monitoring — drift detection, performance anomalies, adversarial input identification",
    "AI_SEC: enforce data loss prevention for AI — prevent sensitive data leakage through model memorization",
    "AI_SEC: implement AI governance framework — model risk management, ethical review, regulatory compliance",
]

SECURITY_FILES["area_ai_ml_security_advanced"] = [
    "AI_ADV: deploy adversarial ML defense — robust training, input perturbation detection, certified defenses",
    "AI_ADV: implement federated learning security — Byzantine-resilient aggregation, differential privacy",
    "AI_ADV: deploy model watermarking — intellectual property protection, model theft detection",
    "AI_ADV: implement LLM security testing — automated red teaming, benchmark against known attack taxonomies",
    "AI_ADV: deploy secure multi-party computation for ML — train models on encrypted data across organizations",
    "AI_ADV: implement model explainability — SHAP/LIME for security decisions, audit trail for ML verdicts",
    "AI_ADV: deploy AI-powered SOC automation — LLM-assisted alert triage, natural language threat queries",
    "AI_ADV: implement deepfake detection — media authentication, digital provenance, C2PA content credentials",
    "AI_ADV: deploy continuous model validation — shadow scoring, champion-challenger, rollback on degradation",
    "AI_ADV: implement AI incident response — procedures for compromised models, data poisoning, model inversion",
]

SECURITY_FILES["area_supply_chain_security_primary"] = [
    "SUPPLY: implement SBOM management — generate CycloneDX/SPDX for all software, track components lifecycle",
    "SUPPLY: deploy dependency scanning — monitor all package dependencies for known CVEs, auto-alert on new",
    "SUPPLY: enforce vendor security assessment — SIG questionnaire, SOC2 requirement, annual reassessment",
    "SUPPLY: implement build pipeline security — SLSA Level 3, reproducible builds, provenance attestation",
    "SUPPLY: deploy artifact signing — Sigstore/cosign for container images, signed releases with Keyless",
    "SUPPLY: enforce third-party code review — review open-source libraries before adoption, monitor maintainers",
    "SUPPLY: implement software composition analysis — continuous monitoring of transitive dependencies",
    "SUPPLY: deploy package repository security — private registry mirrors, namespace protection, typosquat detection",
    "SUPPLY: enforce vendor access management — JIT access, dedicated accounts, network segmentation per vendor",
    "SUPPLY: implement supply chain incident response — playbook for compromised dependency, rapid component swap",
]

SECURITY_FILES["area_supply_chain_security_advanced"] = [
    "SUPPLY_ADV: deploy dependency confusion prevention — namespace claiming, scope lockfiles, registry priority",
    "SUPPLY_ADV: implement binary analysis — reverse-engineer third-party binaries, compare with source builds",
    "SUPPLY_ADV: deploy software transparency logs — Rekor integration, tamper-evident build records",
    "SUPPLY_ADV: implement VEX (Vulnerability Exploitability eXchange) — communicate which CVEs actually affect you",
    "SUPPLY_ADV: deploy runtime SBOM verification — validate deployed components match signed SBOM at startup",
    "SUPPLY_ADV: implement vendor monitoring — continuous SecurityScorecard/BitSight, alert on score drops",
    "SUPPLY_ADV: deploy hardware supply chain verification — component authentication, anti-counterfeit measures",
    "SUPPLY_ADV: implement open-source contribution security — GPG-signed commits, review bot integration",
    "SUPPLY_ADV: deploy software bill of materials sharing — industry SBOM exchange, regulatory compliance",
    "SUPPLY_ADV: implement supply chain risk scoring — composite score across code, build, deploy, runtime",
]

SECURITY_FILES["area_privacy_engineering_primary"] = [
    "PRIV: implement privacy by design — embed privacy requirements in system architecture from inception",
    "PRIV: deploy consent management — granular consent collection, preference center, withdrawal workflow",
    "PRIV: enforce data minimization — collect only necessary data, pseudonymize where possible, retention limits",
    "PRIV: implement DPIA (Data Protection Impact Assessment) — mandatory for high-risk processing activities",
    "PRIV: deploy data subject request automation — identity verification, data retrieval, response within 30 days",
    "PRIV: enforce purpose limitation — data used only for collected purpose, secondary use requires new consent",
    "PRIV: implement records of processing activities — Article 30 ROPA, maintained current, auditable",
    "PRIV: deploy cookie and tracking consent — CMP integration, no tracking before consent, preference honored",
    "PRIV: enforce cross-border transfer controls — SCCs, BCRs, adequacy decisions, transfer impact assessments",
    "PRIV: implement privacy training — annual mandatory, role-specific for developers and data handlers",
]

SECURITY_FILES["area_privacy_engineering_advanced"] = [
    "PRIV_ADV: deploy differential privacy — mathematical privacy guarantees for analytics and ML training",
    "PRIV_ADV: implement homomorphic encryption — compute on encrypted data, privacy-preserving analytics PoC",
    "PRIV_ADV: deploy synthetic data generation — privacy-safe training data, statistical fidelity validation",
    "PRIV_ADV: implement privacy-preserving record linkage — match records across datasets without exposing PII",
    "PRIV_ADV: deploy federated analytics — aggregate insights across organizations without sharing raw data",
    "PRIV_ADV: implement data clean rooms — controlled environments for cross-party data analysis",
    "PRIV_ADV: deploy privacy-enhancing computation — secure enclaves, multiparty computation, zero-knowledge proofs",
    "PRIV_ADV: implement automated privacy scanning — detect PII in databases, file shares, cloud storage continuously",
    "PRIV_ADV: deploy privacy metrics — track data subject requests, consent rates, breach impact, compliance score",
    "PRIV_ADV: implement age-appropriate design — children's privacy protections, COPPA/UK AADC compliance",
]

SECURITY_FILES["area_devsecops_primary"] = [
    "DEVSECOPS: implement shift-left security — integrate SAST/SCA into IDE plugins for real-time developer feedback",
    "DEVSECOPS: deploy infrastructure-as-code scanning — Checkov/tfsec for Terraform, cfn-lint for CloudFormation",
    "DEVSECOPS: enforce pre-commit hooks — detect secrets, lint Dockerfiles, validate YAML schemas before push",
    "DEVSECOPS: implement security unit tests — test authentication flows, authorization boundaries, input validation",
    "DEVSECOPS: deploy container hardening in CI — distroless base images, non-root users, read-only filesystem",
    "DEVSECOPS: enforce branch protection — require signed commits, 2 reviewers, passing security checks to merge",
    "DEVSECOPS: implement security chaos engineering — inject faults, test circuit breakers, validate error handling",
    "DEVSECOPS: deploy runtime security scanning — Falco/Sysdig for container workloads, alert on anomalous syscalls",
    "DEVSECOPS: enforce secrets management in pipelines — no hardcoded creds, inject from vault at build/deploy time",
    "DEVSECOPS: implement security metrics in CI — track vuln trends, MTTR for security bugs, coverage of security tests",
]

SECURITY_FILES["area_devsecops_advanced"] = [
    "DEVSECOPS_ADV: deploy policy-as-code — OPA/Rego policies enforced at admission, build, and deploy gates",
    "DEVSECOPS_ADV: implement immutable deployments — blue-green/canary with automated rollback on security signals",
    "DEVSECOPS_ADV: deploy eBPF-based security monitoring — kernel-level visibility without agent overhead",
    "DEVSECOPS_ADV: implement SLSA framework — provenance, hermetic builds, two-person review, build service",
    "DEVSECOPS_ADV: deploy software factory security — secure the CI/CD system itself, runner hardening, audit logs",
    "DEVSECOPS_ADV: implement security SLOs — define security service-level objectives alongside reliability SLOs",
    "DEVSECOPS_ADV: deploy GitOps security model — declarative state, drift detection, reconciliation loop",
    "DEVSECOPS_ADV: implement feature flag security — gate risky features, kill switch capability, gradual rollout",
    "DEVSECOPS_ADV: deploy pipeline-aware WAF — WAF rules auto-updated from API schema changes in CI/CD",
    "DEVSECOPS_ADV: implement security game days — team exercises simulating supply chain attacks on build systems",
]

SECURITY_FILES["area_zero_trust_primary"] = [
    "ZT: implement identity-centric access — authenticate and authorize every request regardless of network location",
    "ZT: deploy device trust verification — check device health, compliance, patch status before granting access",
    "ZT: enforce microsegmentation — workload-level network policies, deny-all default, explicit allow per service",
    "ZT: implement continuous authentication — re-verify identity risk score at each resource access transaction",
    "ZT: deploy software-defined perimeter — make applications invisible until authenticated and authorized",
    "ZT: enforce data-centric security — classify and protect data at rest, in transit, and in use regardless of location",
    "ZT: implement just-in-time access — time-bounded privilege elevation, auto-expire, require justification",
    "ZT: deploy context-aware access policies — evaluate user, device, location, time, behavior for every request",
    "ZT: enforce encryption everywhere — mTLS for service mesh, WireGuard for infrastructure, E2EE for sensitive data",
    "ZT: implement zero trust network access (ZTNA) — replace VPN with per-application tunnels, least-privilege connectivity",
]

SECURITY_FILES["area_zero_trust_advanced"] = [
    "ZT_ADV: deploy CISA Zero Trust Maturity Model — assess across identity, devices, networks, apps, data pillars",
    "ZT_ADV: implement identity governance in zero trust — continuous certification, auto-revoke stale entitlements",
    "ZT_ADV: deploy behavioral biometrics — continuous authentication via typing patterns, mouse movement, gait",
    "ZT_ADV: implement zero trust for IoT — device identity certificates, network microsegmentation, behavior baseline",
    "ZT_ADV: deploy service mesh security — Istio/Linkerd with mTLS, authorization policies, observability",
    "ZT_ADV: implement zero trust analytics — correlate access decisions across pillars for anomaly detection",
    "ZT_ADV: deploy SASE architecture — converge networking and security, cloud-delivered zero trust access",
    "ZT_ADV: implement zero trust for legacy systems — reverse proxy, protocol translation, identity injection",
    "ZT_ADV: deploy zero trust for multi-cloud — unified policy engine across AWS/Azure/GCP, consistent enforcement",
    "ZT_ADV: implement zero trust maturity metrics — measure progress across pillars, track automation coverage",
]

# Verify we have exactly 88 files
assert len(SECURITY_FILES) == 88, f"Expected 88 files, got {len(SECURITY_FILES)}"

# Verify each file has exactly 10 values
for name, values in SECURITY_FILES.items():
    assert len(values) == 10, f"File '{name}' has {len(values)} values, expected 10"
