# Interview Questions — Task 5

**1. What is Wireshark used for?**
Wireshark is a free, open-source network protocol analyser. It captures packets from a network interface (or opens saved .pcap files) and decodes them into readable fields for thousands of protocols. It's used for network troubleshooting, security analysis and incident response (spotting malware traffic, scans, data leaks), learning how protocols work, and debugging applications.

**2. What is a packet?**
A small unit of data sent over a network. It has **headers** (addressing and control information, such as source/destination MAC, IP and port, sequence numbers and flags) and a **payload** (the actual data). Large data is split into many packets, which are reassembled at the destination. In Wireshark each row is one frame/packet.

**3. How to filter packets in Wireshark?**
- **Display filters** (in the filter bar after capturing) hide everything that doesn't match: `dns`, `http`, `tcp.port == 443`, `ip.addr == 10.44.0.1`, `tcp.flags.syn == 1`, `http.request.method == "POST"`. Combine them with `&&`, `||` and `!`.
- **Capture filters** (BPF syntax, set before capturing) record only matching traffic: `port 53`, `host 10.44.0.1`.
- You can also right-click a field and choose **Apply as Filter**, or use **Statistics → Protocol Hierarchy / Conversations**.

**4. What is the difference between TCP and UDP?**
**TCP** is connection-oriented and reliable: it sets up a connection with a three-way handshake (SYN, SYN-ACK, ACK), numbers and acknowledges data, resends lost packets, keeps order, and controls the flow rate. It's used by HTTP/HTTPS, SSH and email. **UDP** is connectionless: it sends datagrams with no handshake, acknowledgement or retransmission, so it's faster with less overhead but packets can be lost. It's used by DNS, streaming, VoIP and gaming. In this capture, the web traffic used TCP and DNS used UDP.

**5. What is a DNS query packet?**
A packet (usually UDP port 53) in which a client asks a DNS server to translate a domain name into a record, e.g. "A record for www.lab.test?". It contains a transaction ID, flags, the query name and the record type (A, AAAA, MX, PTR…). The server replies with a **response** packet carrying the same ID and the answer (here `10.44.0.1`). Filter: `dns.flags.response == 0` shows only queries.

**6. How can packet capture help in troubleshooting?**
It shows what is really on the wire instead of guessing. You can see whether DNS resolves, whether the TCP handshake completes or gets an RST (closed port or firewall), find retransmissions and packet loss, measure delays, read HTTP error codes (404, 500), spot TLS handshake failures, and confirm whether traffic even leaves the machine. Example from this capture: the SYN → RST on port 8080 proves the service is down, not the network.

**7. What is a protocol?**
An agreed set of rules for how devices format, send, receive and interpret data, so different systems can talk to each other. Protocols work in layers (TCP/IP model): Ethernet/ARP (link), IP/ICMP (network), TCP/UDP (transport), HTTP/DNS/TLS (application).

**8. Can Wireshark decrypt encrypted traffic?**
Not by itself. Without the keys, TLS/HTTPS traffic shows only the handshake (e.g. SNI) and "Application Data". It **can** decrypt if you give it the keys: for TLS 1.3 / ECDHE, a key log file (`SSLKEYLOGFILE` exported by the browser) set under Preferences → Protocols → TLS. For old RSA key exchange, the server's private key works. WPA/WPA2 Wi-Fi can be decrypted with the passphrase. That's why, in this task, the HTTP password was readable but the HTTPS request was not.
