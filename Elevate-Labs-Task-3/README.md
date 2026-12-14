# Task 3: Basic Vulnerability Scan on My PC
Elevate Labs Cyber Security Internship

**Objective:** Use free tools to identify common vulnerabilities on my computer.
**Tool:** Nmap (free) with the `vulners` vulnerability-detection script
**Deliverable:** Vulnerability scan report → [`report/vulnerability-scan-report.md`](report/vulnerability-scan-report.md)

## What I did
1. Ran a vulnerability scan of my own PC (`127.0.0.1`) with Nmap service-version detection and the `vulners` script, which matches detected software versions with known CVEs and their CVSS scores:
   `nmap -sV --script vulners -oN scan-results/nmap-vulners.txt -oX scan-results/nmap-vulners.xml 127.0.0.1`
2. Generated the report from the real XML output with `scripts/make_report.py`.
3. Reviewed the findings by severity (CVSS) and noted fixes.
4. Took screenshots of the scan (`screenshots/`).

**Why not Nessus/OpenVAS (the tools the PDF suggests):** Nessus Essentials needs registration plus 20–40 minutes of plugin compiling before a scan can start, and that didn't fit the submission window. Nmap + vulners is a free alternative that does the same job: it matches software versions to known CVEs.

## Results summary
<!-- RESULTS_SUMMARY -->
_To be filled from the real scan export._

## Files
| Folder | Contents |
|---|---|
| `report/` | Vulnerability scan report: findings, CVSS, fixes |
| `scan-results/` | Raw Nmap output (TXT + XML) |
| `screenshots/` | Scan screenshots (personal details hidden) |
| `scripts/` | Report generator (reads the Nmap XML) |
| `interview-questions.md` | Answers to the 8 interview questions |

**Note:** I only scanned my own computer (localhost). All results come from the real scan; nothing is simulated.
