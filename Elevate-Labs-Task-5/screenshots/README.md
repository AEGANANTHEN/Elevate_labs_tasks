# Screenshots

Real screenshots of Wireshark 4.2.2 with `../capture/task5-capture.pcap` open.

| File | Shows | PDF hint |
|---|---|---|
| `01-all-packets.png` | All 93 packets: ARP, ICMP, DNS, TCP, HTTP | 6 |
| `02-filter-dns.png` | Display filter `dns`: queries and responses | 5 |
| `03-filter-http-post-cleartext.png` | Filter `http`, frame 48 selected: password readable in the packet bytes | 5, 8 |
| `04-filter-tls-encrypted.png` | Filter `tls`: Client Hello (SNI) and encrypted Application Data | 5 |
| `05-filter-tcp-handshake-reset.png` | Filter `tcp.flags.syn==1 \|\| tcp.flags.reset==1`: handshakes and RST | 5 |
| `06-filter-icmp-arp.png` | Filter `icmp \|\| arp`: ping and ARP | 5 |
| `07-protocol-hierarchy.png` | Statistics → Protocol Hierarchy: all protocols with packet counts | 6 |
