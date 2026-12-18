# Task 5: Capture and Analyze Network Traffic Using Wireshark
Elevate Labs Cyber Security Internship

**Objective:** Capture live network packets and identify basic protocols and traffic types.
**Tool:** Wireshark 4.2.2 (free), including TShark, its command-line capture tool
**Deliverables:** Packet capture → [`capture/task5-capture.pcap`](capture/task5-capture.pcap) · Report → [`report/protocol-analysis-report.md`](report/protocol-analysis-report.md)

## What I did
1. Installed Wireshark on Ubuntu 24.04 and set up a two-host lab: a server (`10.44.0.1`) with a DNS server and a website on HTTP and HTTPS, and a client (`10.44.0.2`).
2. Started a live capture on the server's active interface, which stopped automatically after **60 seconds**.
3. Generated traffic from the client: **ping**, **DNS lookups**, and **browsing the website** (HTTP and HTTPS), plus one connection to a closed port.
4. Exported the capture as a **.pcap** file (93 packets).
5. Opened it in Wireshark and applied protocol filters: `dns`, `http`, `tls`, `tcp.flags.syn==1 || tcp.flags.reset==1`, `icmp || arp`, and **Statistics → Protocol Hierarchy**.

## Protocols identified (9)
| Protocol | Packets | Example |
|---|---|---|
| Ethernet | 93 | Every frame |
| ARP | 2 | "Who has 10.44.0.1? Tell 10.44.0.2" |
| IPv4 | 91 | 10.44.0.2 ↔ 10.44.0.1 |
| ICMP | 12 | Ping echo request/reply |
| UDP | 22 | Carries DNS |
| DNS | 22 | `www.lab.test` → `10.44.0.1` |
| TCP | 57 | Handshakes, FIN close, RST from closed port 8080 |
| HTTP | 6 | GET 200, GET 404, POST /login |
| TLS 1.3 | 9 | HTTPS: only the handshake is readable; the content is encrypted |

**Main finding:** the HTTP login request showed the password in readable plain text (`user=demo&pass=demo123`, test values), while the same website over HTTPS showed only encrypted data.

![Protocol hierarchy](screenshots/07-protocol-hierarchy.png)

## Files
| Path | Contents |
|---|---|
| `capture/task5-capture.pcap` | The packet capture (open it in Wireshark) |
| `report/protocol-analysis-report.md` | Protocols identified, packet details, findings |
| `screenshots/` | Wireshark screenshots: packet list, each filter, protocol hierarchy |
| `analysis/` | Text output of each filter and statistic (TShark) |
| `logs/capture-session.log` | Log of the capture run and the traffic generated |
| `scripts/capture_lab.sh` | Script that set up the lab, captured and generated traffic |
| `interview-questions.md` | Answers to the 8 interview questions |

**Note:** The capture was taken in a private lab (two virtual hosts connected by a virtual Ethernet cable on one Ubuntu machine), not on the public internet, so the .pcap contains no personal data. The "website" is a small local test site, and the login details are dummy values.
