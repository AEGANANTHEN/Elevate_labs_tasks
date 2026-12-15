# Task 4: Setup and Use a Firewall on Windows/Linux
Elevate Labs Cyber Security Internship

**Objective:** Configure and test basic firewall rules to allow or block traffic.
**Tool:** UFW (Uncomplicated Firewall) on Ubuntu 24.04.5 LTS
**Deliverable:** Screenshots and the configuration file showing the firewall rules applied → [`screenshots/`](screenshots/), [`config/user.rules.with-block-23`](config/user.rules.with-block-23)

## What I did
1. Listed the current firewall rules: UFW was **inactive**, and the iptables INPUT policy was ACCEPT.
2. Tested from a second machine (a separate network namespace, `10.44.0.2`): ports **23** and **22** were both reachable.
3. Added `ufw allow 22/tcp` (keeps SSH working) and `ufw deny 23/tcp` (blocks Telnet), then enabled UFW.
4. Tested again: **port 23 timed out** (9 packets dropped by the rule) and **port 22 still connected**.
5. Removed the test rule with `ufw delete deny 23/tcp`. Port 23 connected again, which proves the rule caused the block.
6. Reset UFW to its original state (inactive, default policies) and removed the lab setup.

All commands and their real output: [`logs/firewall-session.log`](logs/firewall-session.log). Step-by-step write-up: [`report/firewall-configuration-report.md`](report/firewall-configuration-report.md).

## Results
| Test (from client 10.44.0.2) | Firewall off | `deny 23/tcp` active | Rule removed |
|---|---|---|---|
| Telnet to port 23 | ✅ Connected | ❌ Timed out (DROP) | ✅ Connected |
| Port 22 (SSH) | ✅ Connected | ✅ Connected (`allow 22/tcp`) | ✅ Connected |

![Port 23 blocked, 22 allowed](screenshots/03-test-port23-blocked.png)

## Files
| Path | Contents |
|---|---|
| `screenshots/` | Terminal screenshots of each step |
| `config/user.rules.with-block-23` | UFW rules file captured while the rules were active |
| `logs/firewall-session.log` | Full session: every command and its output |
| `scripts/firewall_lab.sh` | The script that ran the lab (reproducible) |
| `report/` | Step-by-step commands, Windows Firewall steps, and how a firewall filters traffic |
| `interview-questions.md` | Answers to the 8 interview questions |

**Note:** The lab ran on an Ubuntu 24.04 Linux machine. The "remote" client was a separate Linux network namespace connected by a virtual cable (veth pair), so its traffic really passed through the firewall. Port 23 was served by a plain TCP test listener (`nc -l -p 23`), not a real Telnet server. The screenshots are renders of the real terminal output in `logs/firewall-session.log`.
