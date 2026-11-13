<h1 align="center">Danielle Respes</h1>
<p align="center">
<strong>Senior Endpoint Technician &nbsp;|&nbsp; Threat Hunting &nbsp;|&nbsp; Detection Engineering &nbsp;|&nbsp; Incident Response</strong>
</p>
<p align="center">
<a href="https://www.linkedin.com/in/danielle-respes-64113767/">LinkedIn</a> &nbsp;|&nbsp;
<strong>   CompTIA Security+ (expected November 2026)</strong> &nbsp;|&nbsp;
<strong>   U.S. Citizen · Security Clearance Eligible</strong>
</p>

---

**Cyber Range Internship:** LOG(N) Pacific | **Tools:** Sentinel · KQL · Defender XDR · Tenable · MITRE ATT&CK · NIST

---

I'm a Senior Endpoint Technician at Council Rock School District (8,000+ users) transitioning into threat detection and incident response. I'm interning at LOG(N) Pacific on detection engineering and vulnerability management — self-funded and self-directed. Learning by doing real investigations, writing detection and hunting queries, and documenting my methodology so my work is transparent and reproducible.

---

## Recent Threat Hunts

| Investigation | Focus | Status |
|---|---|---|
| [Threat Hunt: PHP2SHELL (Nov 2026)](https://github.com/Danielle-Respes/REPO_NAME) | Investigated a WordPress web server takeover on Linux: malformed file uploads targeting PHP's `session.upload_progress` feature led to a web shell driven by a hidden, double-encoded HTTP header. Traced discovery, database credential access, a hidden `/dev/shm` implant with cron persistence, and a failed attempt to stop Sysmon, auditd and Splunk, across 5 log tables with KQL. Caught a 4-hour time-zone mismatch between logs. | Completed |
| [Threat Hunt: QUARTZFANG (Oct 2026)](https://github.com/Danielle-Respes/Threat-Hunt-QUARTZFANG-2026) | Investigated an AI-directed espionage intrusion modeled on Anthropic's Campaign C0062: an SSRF in a document preview API led to a Redis cron backdoor, credential theft, database dumping, encrypted HTTPS exfiltration and a sudo backdoor account. Traced it across 4 hosts and 9 Sentinel tables with KQL, caught 2 fabricated claims in the attacker's AI agent log, and ruled out 4 look-alike noise patterns. 28/28 flags solved. | Completed |
| [Threat Hunt: EchoLeak (Oct 2026)](https://github.com/Danielle-Respes/Threat-Hunt-EchoLeak-Copilot-Prompt-Injection-Sentinel-KQL-Oct-2026) | Investigated how hidden instructions in an email attachment hijacked Microsoft 365 Copilot (CVE-2025-32711), leading to 13 confidential files being accessed and leaked through image links. Used Sentinel and KQL across Office, Copilot and Entra logs. | Completed |

---


## Professional Focus

I'm an endpoint support technician transitioning into security. In my current help desk role I'm applying what I'm learning in security, including alert triage, identity response, and KQL investigation.

| Investigation | Focus | Status |
|---|---|---|
| [Help Desk Security Playbook](https://github.com/Danielle-Respes/HelpDesk-Security-Playbook) | Applying alert triage, identity response, and KQL investigation in my current help desk role. | Active |

---

## Completed Investigations

| Project | Description | Tools |
|---|---|---|
| [Hidden Directive DFIR](https://github.com/Danielle-Respes/Hidden-Directive-Threat-Hunt-Investigation-Sentinel-MDE-2026) | 12-phase incident reconstruction — Greenfield Logistics intrusion. Sentinel + Defender XDR telemetry. Full incident report with evidence citations. Completed August 2026. | Sentinel · Defender XDR · KQL |
| [Northpeak Descent](https://github.com/Danielle-Respes/Northpeak-Descent-Cross-Platform-Intrusion-Sentinel-KQL-2026) | Cross-platform intrusion hunt across Windows and Linux (June 2026). Solved all 19 flags across 5 sections: valid-account RDP, Linux recon, NetExec SMB pivot, Run-key persistence, encoded beacons to look-alike C2 domains, and customer data exfiltration. Initial "Linux first" theory was wrong; disproved it with timestamps and worked it from the evidence. | Sentinel · Defender XDR · KQL |
| [Vulnerability Management Program](https://github.com/Danielle-Respes/Vulnerability-Management) | Full program lifecycle: policy drafting, authenticated Tenable scans, CVSS prioritization, 4 remediation rounds, Change Advisory Board presentation. | Tenable · Azure VMs · NIST |

---



## Area of Focus

**Detection Engineering:** Building KQL hunting queries and Sentinel detections for MITRE ATT&CK techniques. Full cycle: research → query → test → deploy → analyst playbook. Part of LOG(N) Pacific internship.

**Threat Hunting:**     Lateral movement detection (practicing about 3 hunts per month through the LOG(N) Pacific internship)

---

## Technical Stack

**SIEM / XDR:** Microsoft Sentinel · Defender for Endpoint · Defender XDR

**Detection & Hunting:** KQL · Advanced Hunting · Tenable Nessus · CVSS

**Identity & Access:**  Entra ID (formerly Azure AD) · MFA · Conditional Access · Microsoft 365 · Intune

**Frameworks:** NIST CSF · NIST 800-53 · NIST 800-61 · MITRE ATT&CK

**Scripting:** PowerShell · KQL

**Security Operations:** Incident response · Log analysis · Artifact analysis 

---

## Education & Certifications

**In Progress:**    CompTIA Security+ (expected November 2026)

**Coursework:** MD-102 (Endpoint Administrator) · AZ-104 (Azure Administrator)

**Clearance:** U.S. Citizen · Ability to Obtain Security Clearance
