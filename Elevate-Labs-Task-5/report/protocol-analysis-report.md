# Packet Capture and Protocol Analysis Report

**Task:** Elevate Labs Cyber Security Internship — Task 5 · **Tools:** Wireshark 4.2.2 / TShark 4.2.2 (free) · **Date:** 18 Dec 2026

## 0. Task checklist (Hints / Mini Guide from the task PDF)

| # | PDF hint | Done | Evidence |
|---|---|---|---|
| 1 | Install Wireshark | ✅ | Wireshark 4.2.2 + TShark (Wireshark's command-line capture tool) on Ubuntu 24.04 |
| 2 | Start capturing on the active network interface | ✅ | `tshark -i veth-host -a duration:60 -F pcap -w task5-capture.pcap` |
| 3 | Browse a website / ping a server to generate traffic | ✅ | Client pinged the server, did DNS lookups, and opened the website over HTTP and HTTPS (`logs/capture-session.log`) |
| 4 | Stop the capture after a minute | ✅ | Auto-stop after 60 s (`-a duration:60`) → 93 packets |
| 5 | Filter packets by protocol | ✅ | Display filters `dns`, `http`, `tls`, `tcp.flags.syn==1 \|\| tcp.flags.reset==1`, `icmp \|\| arp` (screenshots 02–06) |
| 6 | Identify at least 3 different protocols | ✅ | **9 identified:** Ethernet, ARP, IPv4, ICMP, UDP, DNS, TCP, HTTP, TLS 1.3 (screenshot 07) |
| 7 | Export the capture as a .pcap file | ✅ | `capture/task5-capture.pcap` (pcap format, 13 kB, SHA-256 `10bf8e67…5fe4f`) |
| 8 | Summarize findings and packet details | ✅ | §3 and §4 below |

## 1. Capture setup

| Role | Address | Services / actions |
|---|---|---|
| Server | `10.44.0.1` (interface `veth-host`, MAC `22:f6:09:2f:c2:64`) | DNS server for `lab.test` (dnsmasq), web server on HTTP port 80 and HTTPS port 443 |
| Client | `10.44.0.2` (MAC `d2:f6:83:9d:72:b5`) | `ping`, `dig`, and `curl` to browse `http://www.lab.test/` and `https://www.lab.test/` |

The capture was taken in an isolated two-host lab on one Ubuntu machine. The client runs in its own network namespace and is connected to the server by a virtual Ethernet cable (veth pair), so every packet is real network traffic, captured on the server's active interface. A private lab was used instead of the internet so the published .pcap contains no personal or third-party data.

## 2. Capture summary (from `capinfos`)

| Item | Value |
|---|---|
| File | `capture/task5-capture.pcap` (Wireshark/tcpdump pcap) |
| Packets | **93** |
| Capture length | Capture ran for 60 s; packets fall within a 14.2 s window (15:42:47 → 15:43:01 UTC) |
| Data | 11,669 bytes, average packet 125 bytes |

## 3. Protocols identified (Statistics → Protocol Hierarchy)

| Layer | Protocol | Packets | Wireshark filter | What was seen |
|---|---|---|---|---|
| 2 – Link | **Ethernet II** | 93 | `eth` | Every frame; client and server MAC addresses |
| 2/3 | **ARP** | 2 | `arp` | Frame 1: "Who has 10.44.0.1? Tell 10.44.0.2" (broadcast) → Frame 2: "10.44.0.1 is at 22:f6:09:2f:c2:64" |
| 3 – Network | **IPv4** | 91 | `ip` | All traffic between 10.44.0.2 and 10.44.0.1 |
| 3 | **ICMP** | 12 | `icmp` | 6 Echo requests + 6 Echo replies (ping), each with a matching reply, TTL 64 |
| 4 – Transport | **UDP** | 22 | `udp` | All DNS traffic, port 53 |
| 4 | **TCP** | 57 | `tcp` | 5 connections: 3 × port 80, 1 × port 443, 1 × port 8080 (refused) |
| 7 – Application | **DNS** | 22 | `dns` | 11 queries / 11 responses. `www.lab.test` A → `10.44.0.1`. AAAA and PTR (reverse) queries were answered "Refused" because the lab DNS server only had A records |
| 7 | **HTTP** | 6 | `http` | `GET /index.html` → **200 OK**; `GET /missing-page` → **404**; `POST /login` → **501** (the test server doesn't accept POST) |
| 5–7 | **TLS 1.3** | 9 | `tls` | Client Hello with **SNI = www.lab.test**, Server Hello, then encrypted "Application Data" only |

## 4. Key findings and packet details

1. **TCP three-way handshake** (frames 17–19): `SYN` → `SYN, ACK` → `ACK` between port 46980 and port 80, with MSS 1460 and window scaling. Every connection was closed cleanly with `FIN, ACK` (e.g. frames 26–28).
2. **Closed port → RST** (frames 80–81): the client sent a `SYN` to port 8080; the server answered `RST, ACK` straight away because nothing was listening, and curl reported "connection refused" (exit code 7). This is how port scanners tell a port is closed.
3. **HTTP is plain text.** In frame 48 (`POST /login`), the form data is readable in the packet bytes: `user=demo&pass=demo123` (dummy test values). Anyone who can capture the traffic can read the password (screenshot 03).
4. **HTTPS is encrypted.** On port 443, only the TLS handshake is readable. The Client Hello shows the server name (SNI `www.lab.test`), but the page and request after it are just "Application Data". The same page was fetched (200, 248 bytes), but its contents can't be read in the capture.
5. **DNS comes before HTTP.** Each `curl` first sent a DNS query over UDP 53 (e.g. frames 15–16) before opening the TCP connection. DNS queries and answers are not encrypted, so they show which sites are visited.
6. **ARP comes before IP.** The first two frames are ARP: the client had to learn the server's MAC address before it could send any IP packet.
7. **Ping timing:** replies arrived about 0.02–0.08 ms after each request (local virtual link), with no packet loss (6/6 replies).

**Conclusion:** the capture contains **9 protocols** across all layers of the TCP/IP model. Filtering by protocol makes each conversation easy to isolate, and comparing HTTP with HTTPS shows clearly why unencrypted protocols should not carry passwords.
