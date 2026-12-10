# Elevate Labs Cyber Security Internship — Task 1
## Scan Your Local Network for Open Ports

### Objective
Practice port scanning, service identification, and basic security analysis using Nmap.

### Scope and authorization
The laptop was connected to a college network, and permission to scan other devices was not available. Therefore, the active assessment was restricted to the local loopback interface (`127.0.0.1`). No college-wide or third-party device scan was performed.

The submitted `ipconfig` screenshots have been redacted to remove personal/network identifiers, including usernames, IP addresses, subnet details, gateway information, DNS suffix, and IPv6 addresses.

### Tools
- Nmap 7.95
- Npcap 1.90
- Windows Command Prompt

### Method
Command executed:
```cmd
nmap -sT -sV -oN localhost-scan.txt 127.0.0.1
```
- `-sT`: TCP connect scan.
- `-sV`: attempts service/version identification.
- `-oN`: saves output in normal text format.
- `127.0.0.1`: loopback address (this computer).

### Results
See [`scan-results/localhost-scan.txt`](scan-results/localhost-scan.txt).

| Port | State | Nmap service identification |
|---|---|---|
| 135/tcp | open | Microsoft Windows RPC |
| 445/tcp | open | microsoft-ds? (tentative identification) |
| 3306/tcp | open | MySQL 8.0.46 |

Nmap reported 997 filtered TCP ports (no response) during this scan.

### Analysis and limitations
This was a localhost-only scan. It does not establish whether these services are reachable from another computer or exposed on a network interface. The process/PID investigation was not completed. No vulnerability exploitation, credential testing, or configuration changes were performed.

An open port is not automatically a vulnerability. Each service should be reviewed for necessity, patch status, authentication, firewall scope, and least-privilege configuration.

### Repository contents
- `scan-results/`: actual Nmap scan output.
- `screenshots/`: three redacted screenshots supplied as evidence.
- `reports/`: findings, remediation, and evidence handling notes.
- `interview-questions.md`: practice questions from the task brief.
