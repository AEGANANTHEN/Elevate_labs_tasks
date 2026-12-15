# Firewall Configuration Report: UFW on Ubuntu

**Task:** Elevate Labs Cyber Security Internship — Task 4 · **System:** Ubuntu 24.04.5 LTS, UFW 0.36.2 · **Date:** 15 Dec 2026

## 0. Task checklist (Hints / Mini Guide from the task PDF)

| # | PDF hint | Done | Evidence |
|---|---|---|---|
| 1 | Open firewall configuration tool | ✅ | `ufw version` → ufw 0.36.2 (screenshot 01) |
| 2 | List current firewall rules | ✅ | `ufw status verbose` → inactive; `iptables -S INPUT` → `-P INPUT ACCEPT` (screenshot 01) |
| 3 | Block inbound traffic on a port (23, Telnet) | ✅ | `ufw deny 23/tcp` → `DENY IN` (screenshot 02) |
| 4 | Test the rule by connecting to the port | ✅ | From the client: port 23 timed out, port 22 succeeded; DROP counter 9 packets (screenshot 03) |
| 5 | Allow SSH (port 22) on Linux | ✅ | `ufw allow 22/tcp` → `ALLOW IN` (screenshot 02) |
| 6 | Remove the test block rule to restore the original state | ✅ | `ufw delete deny 23/tcp`, port 23 reachable again, then `ufw reset` → inactive (screenshot 04) |
| 7 | Document commands or GUI steps | ✅ | §2 (Linux, executed) and §3 (Windows GUI/PowerShell reference) |
| 8 | Summarize how a firewall filters traffic | ✅ | §4 |

## 1. Lab setup

| Role | Address | Notes |
|---|---|---|
| Server (firewall) | `10.44.0.1` on `veth-host` | Runs sshd on 22 and a TCP test listener on 23 |
| Client ("remote" PC) | `10.44.0.2` in network namespace `client` | Connected to the server by a veth pair |

Why not test with `127.0.0.1`: UFW always accepts traffic on the loopback interface (`lo`), so a block rule can't be tested from the same machine. Traffic from the client namespace arrives on `veth-host` and passes through the firewall like traffic from a real second computer.

## 2. Commands used (executed; full output in `logs/firewall-session.log`)

| Step | Command | Result |
|---|---|---|
| List rules | `sudo ufw status verbose` | `Status: inactive` |
| List kernel rules | `sudo iptables -S INPUT` | `-P INPUT ACCEPT` |
| Baseline test | `telnet 10.44.0.1 23` / `nc -zv 10.44.0.1 23` (from client) | Connected / succeeded |
| Allow SSH | `sudo ufw allow 22/tcp comment 'Allow SSH'` | Rules updated |
| Block Telnet | `sudo ufw deny 23/tcp comment 'Block Telnet (test rule)'` | Rules updated |
| Enable | `sudo ufw --force enable` | Firewall is active and enabled on system startup |
| Show rules | `sudo ufw status numbered` | `[1] 22/tcp ALLOW IN`, `[2] 23/tcp DENY IN` |
| Rules file | `/etc/ufw/user.rules` | `-A ufw-user-input -p tcp --dport 23 -j DROP` (saved in `config/`) |
| Test block | `telnet 10.44.0.1 23` (from client) | No connection; killed by `timeout` (exit 124) |
| | `nc -zv -w 3 10.44.0.1 23` | `timed out` |
| | `nc -zv -w 3 10.44.0.1 22` | `succeeded` |
| Count drops | `sudo iptables -L ufw-user-input -n -v` | DROP dpt:23 → **9 packets / 540 bytes** |
| Remove test rule | `sudo ufw delete deny 23/tcp` | Rule deleted; only `22/tcp ALLOW IN` left |
| Re-test | `telnet 10.44.0.1 23` (from client) | Connected again |
| Restore original | `sudo ufw --force reset` + default policies | `Status: inactive` |

Note: during the test, the default incoming policy was temporarily set to **allow**. With the default **deny**, port 23 would be blocked anyway, and the test could not prove the deny rule was the cause. Re-testing after deleting the rule (port 23 connected again) confirms it. For real use, the recommended setup is `ufw default deny incoming` + `ufw allow 22/tcp`.

## 3. Windows Firewall equivalent (reference only — not executed in this lab)

**GUI (Windows Defender Firewall with Advanced Security):**
1. Press Win+R, type `wf.msc` and press Enter.
2. Click **Inbound Rules** to see the current rules.
3. Click **New Rule… → Port → TCP, Specific local ports: 23 → Block the connection →** tick all profiles **→ Name:** `Block Telnet 23` **→ Finish**.
4. To test, from another PC run `Test-NetConnection <PC-IP> -Port 23` (it should return `TcpTestSucceeded : False`).
5. To remove it, right-click the rule and choose **Delete**.

**PowerShell (run as Administrator):**
```powershell
Get-NetFirewallRule -Direction Inbound -Enabled True | Select DisplayName, Action | Sort DisplayName
New-NetFirewallRule -DisplayName "Block Telnet 23" -Direction Inbound -Protocol TCP -LocalPort 23 -Action Block
Test-NetConnection -ComputerName <PC-IP> -Port 23
Remove-NetFirewallRule -DisplayName "Block Telnet 23"
```

## 4. How a firewall filters traffic (summary)

A firewall checks every packet against an ordered list of rules and applies the first one that matches. Each rule looks at **direction** (inbound/outbound), **protocol** (TCP/UDP), **port**, and **source/destination address**. If no rule matches, the **default policy** applies.

UFW is a simpler front end for the Linux kernel's netfilter (iptables/nftables). In this lab, a packet coming in to the server went through these checks:
1. **`ufw-before-input`**: always allows loopback traffic, and allows replies to connections that already exist (`ESTABLISHED,RELATED`). This makes UFW **stateful**: replies to allowed connections don't need their own rule.
2. **`ufw-user-input`**: the rules I added. `--dport 22 -j ACCEPT` let SSH in; `--dport 23 -j DROP` silently discarded Telnet packets.
3. **Default policy**: used when nothing above matched.

**DROP** discards the packet without replying, so the client keeps retrying until it times out. That is what the 9 dropped packets (connection attempts sent again and again) and the "timed out" message show. **REJECT** sends back an error instead, so the client fails immediately. Dropping gives an attacker scanning the machine less information.
