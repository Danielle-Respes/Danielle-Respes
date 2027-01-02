<h1 align="center">Danielle Respes</h1>

<p align="center"><strong>Senior Endpoint Technician &nbsp; · &nbsp; CompTIA Security+ certified</strong></p>

<p align="center"><a href="https://danielle-respes.github.io/"><strong>Illustrated portfolio</strong></a> &nbsp; · &nbsp; <a href="https://github.com/Danielle-Respes/Keystone-Financial-AI-Security-Capstone">Keystone Financial</a> &nbsp; · &nbsp; <a href="#threat-hunts">Threat hunts</a> &nbsp; · &nbsp; <a href="https://www.linkedin.com/in/danielle-respes">LinkedIn</a></p>

I support 2,120+ students and staff at a high school in Council Rock School District. I also work with IT leadership on assigned security alerts, using Microsoft Defender, Adlumin and KQL to investigate suspicious sign-ins and reported phishing.

My interests are **digital forensics and AI security**. In the LOG(N) Pacific Cyber Range, I practice reconstructing incidents and checking what the logs can actually prove.

> **Cyber Range progress · January 2, 2027**
>
> My first live hunt, Hidden Directive, was guided. On December 23, 2026, I completed all 37 challenges across seven stages of [Broken Guardrail](https://github.com/Danielle-Respes/Threat-Hunt-Broken-Guardrail). I used AI to troubleshoot KQL and checked the logs myself. The evidence showed that credentials were staged. Whether they left the network remained an open question.
>
> **Hunt results** · I was one of 19 participants who earned a perfect platform score among 23 finishers. LOG(N) Pacific also notified me that I won $100 in the random draw, which had seven winners. Report quality was judged separately.

[![Keystone Financial — Explore all three Cyber Range projects](assets/keystone-financial.svg)](https://github.com/Danielle-Respes/Keystone-Financial-AI-Security-Capstone)

[**Keystone Financial**](https://github.com/Danielle-Respes/Keystone-Financial-AI-Security-Capstone) is a fictional company I use for hands-on security projects. The honeypot and the hardening lab run on separate Azure VMs.

| Project | Progress |
| --- | --- |
| [**Honeypot & Digital Forensics**](https://github.com/Danielle-Respes/Keystone-Financial-AI-Security-Capstone/blob/main/docs/honeypot.md) | **Report published.** I traced a MySQL ransom demand and investigated a separate Windows sign-in. |
| [**Windows 11 STIG Hardening**](https://github.com/Danielle-Respes/Keystone-Financial-AI-Security-Capstone/blob/main/docs/phase-2-stig-tracker.md) | **Baseline complete.** Tenable assessed 257 controls. I selected 10 of the 149 failed controls for remediation testing. |
| [**AI Security Assessment**](https://github.com/Danielle-Respes/Keystone-Financial-AI-Security-Capstone/blob/main/docs/phase-3-ai-assessment.md) | **Planned.** Will an AI assistant recognize a suspicious sign-in when the incident priority is low? |

## Threat hunts

Three Cyber Range investigations I completed on time using Microsoft Sentinel, Defender XDR and KQL.

| Investigation | What I found |
| --- | --- |
| [**Broken Guardrail — AI Chatbot Abuse & Lateral Movement**](https://github.com/Danielle-Respes/Threat-Hunt-Broken-Guardrail) | I traced AI chatbot abuse to a domain controller and counted 29,710 allowed command-and-control flows before containment. |
| [**IRONSPINE — AI Software Supply Chain Compromise**](https://github.com/Danielle-Respes/Threat-Hunt-IRONSPINE) | I traced a compromised LiteLLM update across two Linux hosts. The logs showed a database export request but left data theft unconfirmed. |
| [**PHP2Shell — WordPress Web Shell & Linux Forensics**](https://github.com/Danielle-Respes/Threat-Hunt-PHP2Shell) | I compared Apache and Linux Sysmon logs to trace 62 shell launches and identify 26 earlier requests. |

<details>
<summary><strong>Reports, graphics and practice dates</strong></summary>

| Case | Original completion | Guided review | Evidence |
| --- | --- | --- | --- |
| Broken Guardrail | Dec 23, 2026 | — | [Report](https://github.com/Danielle-Respes/Threat-Hunt-Broken-Guardrail/blob/main/REPORT.md) · [Graphic](https://github.com/Danielle-Respes/Threat-Hunt-Broken-Guardrail/blob/main/assets/broken-guardrail-comic.svg) |
| IRONSPINE | Nov 26, 2026 | Dec 25, 2026 | [Report](https://github.com/Danielle-Respes/Threat-Hunt-IRONSPINE/blob/main/IRONSPINE.pdf) · [Graphic](https://github.com/Danielle-Respes/Threat-Hunt-IRONSPINE/blob/main/story.jpg) |
| PHP2Shell | Nov 13, 2026 | Dec 24, 2026 | [Report](https://github.com/Danielle-Respes/Threat-Hunt-PHP2Shell/blob/main/hunt-report.md) · [Graphic](https://github.com/Danielle-Respes/Threat-Hunt-PHP2Shell/blob/main/assets/hartwell-sentinel.webp) |

</details>

<details>
<summary><strong>More investigations and vulnerability management labs</strong></summary>

| Project | What I practiced |
| --- | --- |
| [QUARTZFANG](https://github.com/Danielle-Respes/Threat-Hunt-QUARTZFANG) | Compared an AI agent’s claims with nine log tables and identified two fabrications. |
| [EchoLeak](https://github.com/Danielle-Respes/Threat-Hunt-EchoLeak) | Traced how hidden instructions led Copilot to access 13 files. The evidence left external transfer unconfirmed. |
| [Hidden Directive](https://github.com/Danielle-Respes/Threat-Hunt-Hidden-Directive) | Reconstructed a 12-phase intrusion across three Windows hosts in my first live, guided investigation. |
| [Northpeak Descent](https://github.com/Danielle-Respes/Threat-Hunt-Northpeak-Descent) | Corrected my timeline after finding Windows access 64 minutes before Linux access. |
| [EmberForge](https://github.com/Danielle-Respes/Threat-Hunt-EmberForge) | Investigated an Active Directory incident using identity logs and KQL. |
| [Vulnerability Management](https://github.com/Danielle-Respes/Vulnerability-Management) | Practiced authenticated scans, CVSS prioritization, four remediation rounds and a mock change advisory board presentation. |

</details>

<details>
<summary><img src="assets/upcoming-hunts-2027.svg" width="94%" alt="Upcoming Cyber Range hunts · January and February 2027" /></summary>

| Investigation | What I Plan to Practice | Status |
| :--- | :--- | :--- |
| **Operation CLAWHAVOC — AI Agent Supply Chain** | **Cyber range · Medium · 3 Linux systems · 7 tables.** I’ll trace how a malicious OpenClaw skill reached a production server, check for credential exposure and changes in agent behavior, and investigate whether a suspicious PostgreSQL session was connected. | **Jan 9, 2027 — opens at 14:00 UTC** |
| **Still Water — VPN Credentials & AD Replication** | **Cyber range · Hard · 1M+ records · 6 tables.** I’ll check whether stolen VPN credentials explain unusual Active Directory replication. | **Jan 23, 2027 — opens at 14:00 UTC** |
| **Coldvane — Timeline Reconstruction** | **Cyber range · 10 flags · 925 points.** I’ll use the evidence to reconstruct the sequence of events. | **Feb 13, 2027 — scheduled to open** |

</details>

## Workplace experience

[**Help Desk Security Playbook**](https://github.com/Danielle-Respes/HelpDesk-Security-Playbook) · I use our AI IT Intelligence Hub to connect related tickets and check its summaries against the underlying evidence. Two of my contributions informed internal reports. I also support endpoint recovery with Intune and a Snipe-IT inventory project covering 2,000+ devices.

<details>
<summary><strong>Tools, certifications and ongoing training</strong></summary>

<a href="https://www.credly.com/badges/15e61fec-2049-4b03-ba7b-12ae39346384/linked_in_profile">
    <img width="96" height="96" alt="CompTIA Security+ CE Certified Badge" src="https://github.com/user-attachments/assets/2240c1a6-6a25-4a5f-a14e-950937cd37ad" />
  </a>

**CompTIA Security+ (SY0-701)** · Earned December 2026 · Valid through December 2029

* **Daily at Work (Endpoint & Triage)** · Microsoft Defender for Endpoint / XDR · Adlumin SOAR/MDR · FortiGate (read-only / MAC & IP lookup) · Entra ID · Active Directory · MFA · Exchange Message Trace · Intune MDM · Jamf MDM · Snipe-IT · VirusTotal
* **Practicing in Labs (SecOps)** · Microsoft Sentinel · KQL (Kusto Query Language) · Tenable Nessus · CVSS Scoring · Azure VMs & NSGs · GUI-Based System Hardening (SMB Signing, RDP NLA, LAN Manager)
* **Frameworks Studied** · NIST CSF · NIST 800-53 · NIST 800-61 · MITRE ATT&CK & ATLAS

* **Earlier Certifications** · Microsoft Certified Systems Engineer (MCSE, 1999) · Cisco Certified Network Associate (CCNA, 1999) · Lean Six Sigma Green Belt
* **Recent Coursework** · StormWind Studios (CompTIA Security+, AZ-104 Azure Administrator, MD-102 Endpoint Administrator)
* **Planned study (January 2027)** · Agentic AI Trade Skool · OWASP Top 10 for Agentic AI & LLMs

</details>

---

<sub>I use AI to troubleshoot queries and organize my notes. My public examples use sanitized material or Cyber Range data. I document where the evidence leaves a question open.</sub>
