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

<p align="center"><a href="https://danielle-respes.github.io/"><strong>View my illustrated security portfolio</strong></a></p>

## About Me

I work in high school IT support as a Senior Endpoint Technician, supporting 2,120+ building users (within an 8,000+ account school district). My work includes help desk support, endpoint reimaging, and security-related triage with Adlumin, Microsoft Defender, Azure/Entra sign-ins, impossible-travel alerts, and phishing investigations. I earned **CompTIA Security+ (SY0-701)** and am expanding my college-level studies and cyber range experience in threat hunting, vulnerability management, and agentic AI security. I'm exploring entry-level security operations, incident analysis, and digital forensics opportunities while continuing to grow my practical skills.

I learn by doing: working through cyber range investigations, practicing KQL, reviewing evidence, and documenting mistakes and corrections. **I use AI as a learning tool** to understand concepts, troubleshoot queries, and organize my notes; my lab write-ups explain when the work was AI-assisted and distinguish verified results from assumptions.

---

## Current Project

### [Keystone Financial — AI Honeypot & STIG Capstone](https://github.com/Danielle-Respes/Keystone-Financial-AI-Security-Capstone)

**In development · Started Dec 28, 2026 · Updated Dec 30, 2026**

[![Keystone Financial project map — From lab to forensic investigation](https://raw.githubusercontent.com/Danielle-Respes/Keystone-Financial-AI-Security-Capstone/main/assets/keystone-project-map.svg)](https://github.com/Danielle-Respes/Keystone-Financial-AI-Security-Capstone)

Instructor-guided Azure lab integrating Windows 11, MySQL, Defender XDR, Log Analytics and Sentinel. I verified 5,134 synthetic database records, six telemetry tables and two enabled detection rules, and prepared a pre-breach investigation baseline. Future work includes evidence-based threat investigation, ten Windows 11 STIGs and controlled AI security evaluation.

**Progress:** Phases 0–5 documented or course checklist completed · Next: Phase 6 — Detect the Breach. Containment verification pending; no compromise established.

[View project overview and technical evidence](https://github.com/Danielle-Respes/Keystone-Financial-AI-Security-Capstone) · [Detailed tracker](https://github.com/Danielle-Respes/Keystone-Financial-AI-Security-Capstone/blob/main/PROJECT-TRACKER.md)

<details>
<summary><strong>Expand individual course milestones and original architecture</strong></summary>

**Phase 0 — Honeypot Architecture**

<p align="center">
  <a href="https://github.com/Danielle-Respes/Keystone-Financial-AI-Security-Capstone/blob/main/assets/phase-0-honeypot-architecture.webp">
    <img width="680" src="https://raw.githubusercontent.com/Danielle-Respes/Keystone-Financial-AI-Security-Capstone/main/assets/phase-0-profile-preview.webp" alt="Cyber Range Phase 0 reference design for Windows 11, MySQL and endpoint monitoring." />
  </a>
</p>

*Cyber Range instructional architecture · Reference design · [View full-size diagram](https://github.com/Danielle-Respes/Keystone-Financial-AI-Security-Capstone/blob/main/assets/phase-0-honeypot-architecture.webp)*

**Project scope:** Honeypot monitoring and digital forensics · 10 Windows 11 DISA STIG assessments · controlled human-versus-AI security evaluation.

**Research question:** Can AI distinguish attempted attacks from confirmed compromise, interpret evidence accurately, and resist manipulation through untrusted data?

**Phase 1 — Build the VM Honeypot** · Completed Dec 28, 2026

Deployed a Windows 11 Azure VM, reviewed network security, onboarded Microsoft Defender for Endpoint and verified a healthy sensor.

**Phase 2 — Install & populate MySQL** · Completed Dec 29, 2026

Installed MySQL 8.0.45, imported 5,134 synthetic records across four tables and verified local query logging in my first hands-on SQL lab.

**Phase 3 — Wire logging to Log Analytics** · Completed Dec 30, 2026

Configured AMA and a custom-text-log DCR; verified the SQL test marker, 47 MySQL log records and 5,552 endpoint records across five Defender tables. [View the Phase 3 evidence table](https://github.com/Danielle-Respes/Keystone-Financial-AI-Security-Capstone/blob/main/docs/phase-1-secops.md#course-phase-3--wire-logging-to-log-analytics).

**Phase 4 — Write Detections** · Completed Dec 30, 2026

Configured two Sentinel scheduled analytics rules with entity mapping. Validated zero matching VM logons and two expected local MySQL connections; corrected a device-name filter. [View the Phase 4 baseline evidence](https://github.com/Danielle-Respes/Keystone-Financial-AI-Security-Capstone/blob/main/docs/phase-1-secops.md#course-phase-4--write-detections).

**Phase 5 — Controlled Honeypot Activation (Weaken & expose)** · Course checklist completed Dec 30, 2026

Captured a pre-breach investigation package (student-reported), recorded the UTC exposure reference using Defender DeviceInfo and verified both scheduled Sentinel rules were enabled. Documented the audit timestamp limitation and learned to scope my detections in the shared SIEM. [View the Phase 5 evidence record](https://github.com/Danielle-Respes/Keystone-Financial-AI-Security-Capstone/blob/main/docs/phase-1-secops.md#course-phase-5--controlled-honeypot-activation-weaken--expose).

**Next: Phase 6 — Detect the Breach (planned Dec 31; containment verification pending)** · STIG checks verified 0/10 · AI tests run 0.

[View all course phases (0–10) and project evidence](https://github.com/Danielle-Respes/Keystone-Financial-AI-Security-Capstone#honeypot-course-roadmap-phases-010)

</details>

---

## Upcoming Projects

| Investigation | What I Plan to Practice | Status |
| :--- | :--- | :--- |
| **Operation CLAWHAVOC — AI Agent Supply Chain** | **Cyber range · Medium · 3 Linux systems · 7 tables.** I’ll trace how a malicious OpenClaw skill reached a production server, check for credential exposure and changes in agent behavior, and investigate whether a suspicious PostgreSQL session was connected. | **Jan 9, 2027 — opens at 14:00 UTC** |
| **Still Water — VPN Credentials & AD Replication** | **Cyber range · Hard · 1M+ records · 6 tables.** I’ll check whether stolen VPN credentials explain unusual Active Directory replication. | **Jan 23, 2027 — opens at 14:00 UTC** |
| **Coldvane — Timeline Reconstruction** | **Cyber range · 10 flags · 925 points.** I’ll use the evidence to reconstruct the sequence of events. | **Feb 13, 2027 — scheduled to open** |

---

## Recent Labs & Threat Hunts

| Investigation | What I Practiced | Status |
| :--- | :--- | :--- |
| [**IRONSPINE — AI Software Supply Chain**](https://github.com/Danielle-Respes/Threat-Hunt-IRONSPINE) | **Cyber range · 23/23 flags · 2,250/2,250 points.** Used Microsoft Defender and KQL to trace a compromised LiteLLM update across Linux build and application servers. Linked seven outbound connections to two Python processes. PostgreSQL logged a customer export request. The evidence supported spread through deployment but left data theft unconfirmed. [Final Hunt Report](https://github.com/Danielle-Respes/Threat-Hunt-IRONSPINE/blob/main/IRONSPINE.pdf) · [Graphic](https://github.com/Danielle-Respes/Threat-Hunt-IRONSPINE/blob/main/story.jpg) | **Nov 26, 2026 — completed on time**<br/>**Dec 25, 2026 — guided second pass** |
| [**PHP2Shell — WordPress & Linux**](https://github.com/Danielle-Respes/Threat-Hunt-PHP2Shell) | **Cyber range · 18/18 flags · 1,750/1,750 points.** Used Microsoft Defender XDR, Sentinel and KQL to compare Apache and Linux Sysmon logs. Traced 62 shell launches on a WordPress server and uncovered 26 earlier requests. An SSH keyword match led to a local key search. The evidence did not establish lateral movement. [Final Hunt Report](https://github.com/Danielle-Respes/Threat-Hunt-PHP2Shell/blob/main/hunt-report.md) · [Graphic](https://github.com/Danielle-Respes/Threat-Hunt-PHP2Shell/blob/main/assets/hartwell-sentinel.webp) | **Nov 13, 2026 — completed on time**<br/>**Dec 24, 2026 — guided second pass** |
| [**Broken Guardrail — AI Chatbot Abuse**](https://github.com/Danielle-Respes/Threat-Hunt-Broken-Guardrail) | **Cyber range · 37/37 flags · 3,200/3,200 points.** Used Microsoft Sentinel and KQL to trace Azure activity to a Python implant on Linux. Correlated chatbot, MCP and Windows Security logs to investigate password resets and confirm lateral movement to the Windows domain controller. Counted 29,710 allowed command-and-control flows before containment. [Final Hunt Report](https://github.com/Danielle-Respes/Threat-Hunt-Broken-Guardrail/blob/main/REPORT.md) · [Graphic](https://github.com/Danielle-Respes/Threat-Hunt-Broken-Guardrail/blob/main/assets/broken-guardrail-comic.svg) | **Dec 23, 2026 — completed on time** |
| [**QUARTZFANG — AI Agent Espionage**](https://github.com/Danielle-Respes/Threat-Hunt-QUARTZFANG) | **Cyber range · 28/28 flags.** Used Microsoft Sentinel and KQL across 4 hosts and 9 tables to trace an AI agent’s attack from a document preview API flaw (SSRF) to credential theft, a PostgreSQL database dump and HTTPS exfiltration. Checked the agent’s claims against system logs and identified two fabrications. | **Oct 2026 — completed** |
| [**EchoLeak — AI Prompt Injection in Copilot**](https://github.com/Danielle-Respes/Threat-Hunt-EchoLeak) | **Cyber range · 17/17 flags.** Used Microsoft Sentinel and KQL to compare Microsoft 365 audit logs, Copilot activity and Entra ID sign-ins. Traced how hidden instructions in an email attachment led Copilot to access 13 confidential files (CVE-2025-32711). The logs couldn’t confirm whether data left the organization. | **Oct 2026 — completed** |
| [**Help Desk Security Playbook — AI IT Intelligence Hub**](https://github.com/Danielle-Respes/HelpDesk-Security-Playbook) | **Workplace ·** I use the **AI IT Intelligence Hub** to connect related SherpaDesk tickets, identify recurring issues across schools and summarize security evidence. I contribute Defender and KQL findings and check how the Hub interprets them. **Two contributions informed internal reports.** I also use Intune for endpoint recovery and Snipe-IT for a 2,000+ device inventory project. | **Active · Dec 2026** |

---

## Earlier Cyber Range Projects

| Project | Summary | Tools Practiced |
| :--- | :--- | :--- |
| [**Hidden Directive — AI Prompt Injection & DFIR (Aug 2026)**](https://github.com/Danielle-Respes/Threat-Hunt-Hidden-Directive) | **My first live, guided cyber range investigation.** The scenario involved hidden instructions in a blog post read by an AI assistant. Reconstructed a 12-phase intrusion across 3 Windows hosts, compared alerts with process and logon records, and traced lateral movement from a workstation to the file server and domain controller. | Microsoft Sentinel · Defender XDR · KQL |
| [**Northpeak Descent — Windows & Linux (Oct 2026)**](https://github.com/Danielle-Respes/Threat-Hunt-Northpeak-Descent) | **Cyber range · 19/19 flags · 5/5 sections.** Compared June logon timestamps and corrected my initial assumption. A valid-account RDP session on Windows came 64 minutes before Linux access. Traced lateral movement back to Windows through NetExec over SMB, registry Run key persistence and command-and-control beacons. | Microsoft Sentinel · Defender XDR · KQL |
| [**Vulnerability Management Lab**](https://github.com/Danielle-Respes/Vulnerability-Management) | Practiced a full vulnerability workflow in Azure: authenticated Tenable Nessus scans, CVSS prioritization, 4 remediation rounds, GUI-based system hardening, and a mock Change Advisory Board (CAB) presentation. | Tenable · Azure VMs · NIST |
| [**EmberForge Source Leak (Sep 2026)**](https://github.com/Danielle-Respes/Threat-Hunt-EmberForge) | Active Directory attack investigation lab practicing identity telemetry review and threat hunting workflows. | Active Directory · KQL |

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

