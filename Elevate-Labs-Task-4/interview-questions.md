# Interview Questions — Task 4

**1. What is a firewall?**
A security system (software or hardware) that controls network traffic going in and out of a computer or network. It uses rules based on IP addresses, ports, protocols and connection state to decide whether each packet is allowed or blocked. Examples: Windows Defender Firewall, UFW/iptables on Linux, and network firewalls such as pfSense.

**2. Difference between stateful and stateless firewall?**
A **stateless** firewall checks each packet on its own (source, destination, port, protocol) and remembers nothing, so return traffic needs its own rules. A **stateful** firewall tracks connections in a state table: once an outgoing or allowed connection is set up, its reply packets are let through automatically, and packets that don't belong to a known connection can be dropped. Stateful filtering is more secure and easier to manage; stateless is faster and simpler. UFW is stateful: its `ESTABLISHED,RELATED` rule lets reply packets through.

**3. What are inbound and outbound rules?**
**Inbound** rules control traffic coming *into* the machine (e.g. someone connecting to your port 23). **Outbound** rules control traffic going *out* (e.g. an app on your PC connecting to a website). A common setup is to deny inbound by default (only allow what you need) and allow outbound.

**4. How does UFW simplify firewall management?**
UFW (Uncomplicated Firewall) replaces long iptables commands with short, readable ones like `ufw allow 22/tcp` or `ufw deny 23/tcp`. It has safe defaults (deny incoming, allow outgoing), numbered rules that are easy to delete (`ufw status numbered`, `ufw delete 2`), app profiles (`ufw allow OpenSSH`), handles IPv4 and IPv6 together, and saves rules so they survive a reboot. In this task, `ufw deny 23/tcp` created the iptables rule `-A ufw-user-input -p tcp --dport 23 -j DROP` automatically.

**5. Why block port 23 (Telnet)?**
Telnet sends everything, including usernames and passwords, in **plain text**, so anyone sniffing the network can read them. It has no encryption or proper authentication, and attackers and botnets (e.g. Mirai) scan for it widely. Use SSH (port 22) instead, which is encrypted.

**6. What are common firewall mistakes?**
- Rules that are too broad ("allow any/any"), or leaving the firewall disabled.
- Locking yourself out by enabling a default-deny firewall before allowing SSH.
- Wrong rule order: a broad allow placed above a specific deny.
- Forgetting IPv6 or outbound rules.
- Leaving temporary test rules in place.
- Exposing admin ports (RDP 3389, SMB 445, databases) to the internet.
- Never reviewing or logging rules.

**7. How does a firewall improve network security?**
It reduces the attack surface by allowing only the services you need and blocking everything else. It stops scans and unwanted connections, can block known-bad IPs, limits the spread of malware inside a network (segmentation), and logs traffic so attacks can be detected and investigated. It's one layer of defence in depth, used together with patching, strong authentication and antivirus.

**8. What is NAT in firewalls?**
Network Address Translation rewrites IP addresses (and often ports) as packets pass through the firewall or router. Most commonly, many devices with private IPs (192.168.x.x) share one public IP to reach the internet (PAT/masquerading). Port forwarding (DNAT) sends incoming traffic on a public port to an internal server. NAT hides internal addresses and means outside hosts can't start connections in unless a forwarding rule exists. It isn't a replacement for firewall rules, though.
