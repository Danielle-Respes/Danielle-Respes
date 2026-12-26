<h1 align="center">Danielle Respes</h1>

<p align="center">
  <strong>CompTIA Security+ (SY0-701)</strong> &nbsp;|&nbsp;
  <strong>Senior Endpoint Technician</strong> &nbsp;|&nbsp;
  <strong>Aspiring Cybersecurity Analyst</strong>
</p>

<p align="center">
  <a href="https://www.credly.com/badges/15e61fec-2049-4b03-ba7b-12ae39346384/linked_in_profile">
    <img width="160" height="160" alt="CompTIA Security+ CE Certified Badge" src="https://github.com/user-attachments/assets/2240c1a6-6a25-4a5f-a14e-950937cd37ad" />
  </a>
</p>

<p align="center">
  <a href="https://www.linkedin.com/in/danielle-respes-64113767/">
    <img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn" />
  </a>
  <img src="https://img.shields.io/badge/CompTIA_Security+-C8202F?style=for-the-badge&logo=comptia&logoColor=white" alt="CompTIA Security+" />
  <img src="https://img.shields.io/badge/U.S._Citizen-Ability_to_Obtain_a_Security_Clearance-1F4E79?style=for-the-badge" alt="U.S. Citizen · Ability to Obtain a Security Clearance" />
</p>

<p align="center">
  <sub><strong>Cert ID:</strong> <code>COMP001022951344</code> (Earned Dec 2026 · Valid Through Dec 2029) &nbsp;·&nbsp; <strong>Internship:</strong> LOG(N) Pacific Cyber Range</sub>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Microsoft_Sentinel-0078D4?style=flat-square&logo=microsoftazure&logoColor=white" alt="Microsoft Sentinel" />
  <img src="https://img.shields.io/badge/Defender_XDR-0078D4?style=flat-square&logo=microsoft&logoColor=white" alt="Defender XDR" />
  <img src="https://img.shields.io/badge/KQL-5C2D91?style=flat-square" alt="KQL" />
  <img src="https://img.shields.io/badge/Adlumin_SOAR%2FMDR-2B2B2B?style=flat-square" alt="Adlumin SOAR/MDR" />
  <img src="https://img.shields.io/badge/FortiGate-EE3124?style=flat-square" alt="FortiGate" />
  <img src="https://img.shields.io/badge/Tenable_Nessus-00B5E2?style=flat-square" alt="Tenable Nessus" />
  <img src="https://img.shields.io/badge/MITRE_ATT%26CK-B22222?style=flat-square" alt="MITRE ATT&CK" />
  <img src="https://img.shields.io/badge/NIST_800--61-333333?style=flat-square" alt="NIST 800-61" />
</p>

<hr />

## About Me

I work in high school IT support as a Senior Endpoint Technician, supporting 2,120+ building users (within an 8,000+ account school district). My work includes help desk support, endpoint reimaging, and security-related triage with Adlumin, Microsoft Defender, Azure/Entra sign-ins, impossible-travel alerts, and phishing investigations. I earned **CompTIA Security+ (SY0-701)** and am expanding my college-level studies and cyber range experience in threat hunting, vulnerability management, and agentic AI security. I'm exploring entry-level security operations, incident analysis, and digital forensics opportunities while continuing to grow my practical skills.

I learn by doing: working through cyber range investigations, practicing KQL, reviewing evidence, and documenting mistakes and corrections. **I use AI as a learning tool** to understand concepts, troubleshoot queries, and organize my notes; my lab write-ups explain when the work was AI-assisted and distinguish verified results from assumptions.

---

## Recent Labs & Threat Hunts

| Investigation | What I Practiced | Status |
| :--- | :--- | :--- |
| [**IRONSPINE — AI Software Supply Chain**](https://github.com/Danielle-Respes/Threat-Hunt-IRONSPINE) | **Cyber range · 23/23 flags · 2,250/2,250 points.** Used Microsoft Defender and AI-assisted KQL to trace a compromised LiteLLM update across Linux build and application servers. Matched seven outbound connections to two Python processes. PostgreSQL logged a customer export request. The evidence couldn’t confirm data theft. [Leadership brief and IT report](https://github.com/Danielle-Respes/Threat-Hunt-IRONSPINE/blob/main/IRONSPINE.pdf) | **Nov 26, 2026 — completed on time**<br/>**Dec 25, 2026 — guided second pass** |
| [**PHP2Shell — The Hartwell Breach**](https://github.com/Danielle-Respes/Threat-Hunt-PHP2Shell-Hartwell-Breach) | **Linux/WordPress cyber range · 18/18 flags · 1,750/1,750 points · 8/8 sections.** Investigated webshell activity, credential access, persistence, possible data transfer and lateral movement using Defender XDR, Sentinel, KQL, Apache and Linux Sysmon logs. On my AI-assisted second pass, I questioned a timestamp and identified 26 earlier requests outside the official window. [Visual timeline](https://github.com/Danielle-Respes/Threat-Hunt-PHP2Shell-Hartwell-Breach/blob/main/investigation-timeline.md). | **Nov 13, 2026 — completed on time**<br/>**Dec 24, 2026 — second pass completed** |
| [**Broken Guardrail — AI-Assisted Threat Hunt (Completed Dec 23, 2026)**](https://github.com/Danielle-Respes/Hunt---Broken-Guardrail) | **Hard cyber range:** 37/37 flags, 3,200/3,200 points, 7/7 stages. Used AI for learning and KQL support while reviewing Azure, Sysmon, Windows Security, LLM/MCP, and network evidence. Traced chatbot password-reset abuse, **lateral movement** to the domain controller through the helpdesk account, share access, persistence, C2 containment, and limits of exfiltration evidence. Includes a visual case story and concise report. | **Completed December 23, 2026 · On time** |
| [**Threat Hunt: QUARTZFANG (Oct 2026)**](https://github.com/Danielle-Respes/Threat-Hunt-QUARTZFANG-2026) | Guided AI-directed espionage scenario modeled on Campaign C0062: SSRF, Redis cron backdoor, credential theft, database dumping, and HTTPS exfiltration. Used KQL across 4 hosts and 9 Sentinel tables to solve **28/28 flags**, flag 2 fabricated attacker log claims, and separate noise from real activity. | **Completed October 2026** |
| [**Threat Hunt: EchoLeak (Oct 2026)**](https://github.com/Danielle-Respes/Threat-Hunt-EchoLeak-Copilot-Prompt-Injection-Sentinel-KQL-Oct-2026) | Traced an indirect Microsoft 365 Copilot prompt injection (`CVE-2025-32711`) where hidden instructions in an email attachment accessed 13 files. Practiced KQL queries across `OfficeActivity`, `CopilotAudit`, and Entra logs (**17/17 flags**). | **Completed October 2026** |
| [**Help Desk Security Playbook**](https://github.com/Danielle-Respes/HelpDesk-Security-Playbook) | Sanitized triage workflows bridging IT support and SecOps: alert/phishing checks (Exchange Message Trace), Adlumin SOAR/MDR containment, proactive student device labeling in Snipe-IT, and using **FortiGate, MAC, and IP addresses** to locate **34 isolated, mislabeled desktops**. | **Active · Ongoing** |

---

## Earlier Cyber Range Projects

| Project | Summary | Tools Practiced |
| :--- | :--- | :--- |
| [**Hidden Directive DFIR (Aug 2026)**](https://github.com/Danielle-Respes/Hidden-Directive-Threat-Hunt-Investigation-Sentinel-MDE-2026) | My first live, unguided-style incident reconstruction (Greenfield Logistics). Practiced tracing a 12-phase intrusion and documenting evidence citations in a full report. | Sentinel · Defender XDR · KQL |
| [**Northpeak Descent (Jun 2026)**](https://github.com/Danielle-Respes/Northpeak-Descent-Cross-Platform-Intrusion-Sentinel-KQL-2026) | Cross-platform Windows & Linux hunt (19 flags across 5 sections): valid-account RDP, NetExec SMB pivot, Run-key persistence, and C2 beacons. Corrected an initial wrong assumption by checking timestamps carefully. | Sentinel · Defender XDR · KQL |
| [**Vulnerability Management Lab**](https://github.com/Danielle-Respes/Vulnerability-Management) | Practiced a full vulnerability workflow in Azure: authenticated Tenable Nessus scans, CVSS prioritization, 4 remediation rounds, GUI-based system hardening, and a mock Change Advisory Board (CAB) presentation. | Tenable · Azure VMs · NIST |
| [**EmberForge Source Leak (Sep 2026)**](https://github.com/Danielle-Respes/EmberForge-Source-Leak) | Active Directory attack investigation lab practicing identity telemetry review and threat hunting workflows. | Active Directory · KQL |

---

## How My IT Work Connects to Security

At Council Rock School District, I support endpoints and users while assisting with security-related triage when assigned. My work includes reviewing Defender and Adlumin alerts, investigating sign-in anomalies and reported phishing, documenting evidence and escalation details, and supporting device recovery or reimaging. Security decisions and response actions are coordinated with IT leadership. **My cyber-range threat hunts and vulnerability management exercises are training projects, not production SOC casework.**

## Tools I Use & Am Learning

* **Daily at Work (Endpoint & Triage):** Microsoft Defender for Endpoint / XDR · Adlumin SOAR/MDR · FortiGate (read-only / MAC & IP lookup) · Entra ID · Active Directory · MFA · Exchange Message Trace · Intune MDM · Jamf MDM · Snipe-IT · VirusTotal
* **Practicing in Labs (SecOps):** Microsoft Sentinel · KQL (Kusto Query Language) · Tenable Nessus · CVSS Scoring · Azure VMs & NSGs · GUI-Based System Hardening (SMB Signing, RDP NLA, LAN Manager)
* **Frameworks Studied:** NIST CSF · NIST 800-53 · NIST 800-61 · MITRE ATT&CK & ATLAS

---

## Certifications & Training

* **CompTIA Security+ (SY0-701)** — Earned December 2026 | Valid Through December 2029 | Cert ID: `COMP001022951344`
* **Earlier Certifications:** Microsoft Certified Systems Engineer (MCSE, 1999) · Cisco Certified Network Associate (CCNA, 1999) · Lean Six Sigma Green Belt
* **Recent Coursework:** StormWind Studios (CompTIA Security+, AZ-104 Azure Administrator, MD-102 Endpoint Administrator)
* **Next Up (Starting January 2027):** Agentic AI Trade Skool · OWASP Top 10 for Agentic AI & LLMs
* **Clearance:** U.S. Citizen · Ability to Obtain a Security Clearance

---

<sub>*All lab write-ups and KQL queries in this portfolio use sanitized or Cyber Range telemetry—no internal school district data is ever shared.*</sub>

