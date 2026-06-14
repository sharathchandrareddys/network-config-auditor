# Network Config Auditor

A Python-based security compliance tool that audits Cisco router
configurations against 10 security best practices and generates
a timestamped CSV report showing PASS/FAIL results per device.

---

## Problem it solves

In large networks, devices can have misconfigurations that create
security risks — telnet enabled, weak SNMP community strings,
missing banners, no AAA. Manually checking every device is slow
and error-prone. This tool automates that process.

---

## How it works

1. Reads configuration files from the sample_configs folder
2. Runs 10 security checks against each config
3. Prints results to the terminal with OK / !! indicators
4. Saves a timestamped CSV report automatically

---

## Security checks performed

| # | Check | Why it matters |
|---|-------|----------------|
| 1 | SSH version 2 | SSHv1 has known vulnerabilities |
| 2 | Telnet disabled | Telnet sends passwords in plain text |
| 3 | Password encryption | Prevents plain text passwords in config |
| 4 | Login banner | Legal requirement for unauthorized access warning |
| 5 | AAA new-model | Centralized authentication and logging |
| 6 | NTP server | Accurate timestamps for log correlation |
| 7 | Remote logging | Sends logs to a central syslog server |
| 8 | CDP disabled | Prevents device information leakage |
| 9 | HTTP server disabled | Reduces attack surface |
| 10 | SNMP v3 | SNMPv1/v2 community strings are insecure |

---

## Sample output

    Auditing router1...
      PASS: 9  FAIL: 1
      [OK] SSH version 2: PASS
      [OK] No telnet on VTY: PASS
      [OK] Password encryption: PASS
      [OK] Login banner: PASS
      [OK] AAA new-model: PASS
      [OK] NTP server: PASS
      [OK] Remote logging: PASS
      [!!] CDP disabled globally: FAIL
      [OK] HTTP server disabled: PASS
      [OK] SNMP v3: PASS

    Auditing router2...
      PASS: 0  FAIL: 10
      [!!] SSH version 2: FAIL
      [!!] No telnet on VTY: FAIL
      [!!] Password encryption: FAIL
      [!!] Login banner: FAIL
      [!!] AAA new-model: FAIL
      [!!] NTP server: FAIL
      [!!] Remote logging: FAIL
      [!!] CDP disabled globally: FAIL
      [!!] HTTP server disabled: FAIL
      [!!] SNMP v3: FAIL

    Report saved: audit_report_20260612_162742.csv

---

## Project structure

    network-config-auditor/
    ├── sample_configs/
    │   ├── router1.txt        well configured router — 9/10 pass
    │   └── router2.txt        poorly configured router — 0/10 pass
    ├── checks.py              10 security check functions
    ├── file_auditor.py        audits local config files
    ├── auditor.py             SSH version for live devices
    ├── test_checks.py         unit tests for all checks
    ├── requirements.txt       Python dependencies
    └── README.md              this file

---

## How to run

Install dependencies:

    pip install -r requirements.txt

Run against sample config files:

    python file_auditor.py

Run against live devices (requires SSH access):

    python auditor.py

---

## Technologies used

- Python 3.x
- Netmiko 4.7.0 — SSH connection library for network devices
- csv — built-in Python library for report generation
- os — built-in Python library for file handling

---

## Skills demonstrated

- Python scripting for network automation
- SSH connectivity to network devices using Netmiko
- Security compliance auditing concepts
- Modular code design — checks are independent and reusable
- CSV report generation
- Real-world network security knowledge

---

## Next steps

- Add support for Juniper and Palo Alto configs
- Add HTML report output with color coded results
- Connect to live devices using Netmiko SSH
- Schedule automated daily audits