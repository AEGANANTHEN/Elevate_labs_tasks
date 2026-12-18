#!/usr/bin/env bash
# capture_lab.sh - Task 5: capture and analyse live traffic with tshark (Wireshark CLI). Run as root on Ubuntu.
#   sudo bash capture_lab.sh <output-dir>
#
# Lab layout (isolated, nothing leaves the machine):
#   Server 10.44.0.1 (veth-host): DNS server (dnsmasq, zone lab.test), web server on HTTP :80 and HTTPS :443
#   Client 10.44.0.2 (network namespace "client"): pings, DNS lookups, browses the website
# tshark captures on veth-host for 60 seconds while the client generates traffic.

set -u
OUT=${1:-.}
mkdir -p "$OUT" /tmp/t5web
PCAP="$OUT/task5-capture.pcap"
C() { ip netns exec client env -u https_proxy -u HTTPS_PROXY -u http_proxy -u HTTP_PROXY "$@"; }
log() { echo "[$(date -u +%H:%M:%S)] $*"; }

log "Setting up lab"
ip netns add client
ip link add veth-host type veth peer name veth-client
ip link set veth-client netns client
ip addr add 10.44.0.1/24 dev veth-host; ip link set veth-host up
C ip addr add 10.44.0.2/24 dev veth-client; C ip link set veth-client up; C ip link set lo up
mkdir -p /etc/netns/client; echo "nameserver 10.44.0.1" > /etc/netns/client/resolv.conf

# Website content
cat > /tmp/t5web/index.html <<'EOF'
<!DOCTYPE html><html><head><title>Task 5 Lab Site</title></head>
<body><h1>Elevate Labs Task 5</h1><p>Test page for packet capture.</p>
<form method="POST" action="/login"><input name="user"><input name="pass" type="password"></form></body></html>
EOF
# DNS server for lab.test
dnsmasq --no-daemon --no-resolv --no-hosts --listen-address=10.44.0.1 --bind-interfaces \
  --address=/www.lab.test/10.44.0.1 --address=/lab.test/10.44.0.1 >/tmp/t5dns.log 2>&1 &
# HTTP server (port 80)
(cd /tmp/t5web && python3 -m http.server 80 --bind 10.44.0.1 >/tmp/t5http.log 2>&1 &)
# HTTPS server (port 443, self-signed certificate)
openssl req -x509 -newkey rsa:2048 -nodes -keyout /tmp/t5web/key.pem -out /tmp/t5web/cert.pem \
  -days 1 -subj "/CN=www.lab.test" >/dev/null 2>&1
(cd /tmp/t5web && openssl s_server -accept 443 -cert cert.pem -key key.pem -WWW -quiet >/tmp/t5https.log 2>&1 &)
sleep 2

log "Starting capture on veth-host for 60 seconds -> $PCAP"
tshark -i veth-host -a duration:60 -F pcap -w "$PCAP" -q 2>/tmp/t5tshark.log &
TS=$!
sleep 3

log "Traffic 1: ping (ICMP)"
C ping -c 4 10.44.0.1
log "Traffic 2: DNS lookups (UDP 53)"
C dig +short www.lab.test A
C dig +short lab.test A
log "Traffic 3: browse the website over HTTP (TCP 80)"
C curl -s -o /dev/null -w "HTTP %{http_code}, %{size_download} bytes\n" http://www.lab.test/index.html
C curl -s -o /dev/null -w "HTTP %{http_code}\n" http://www.lab.test/missing-page
C curl -s -o /dev/null -w "HTTP %{http_code}\n" -d "user=demo&pass=demo123" http://www.lab.test/login
log "Traffic 4: browse the website over HTTPS (TLS on TCP 443)"
C curl -sk -o /dev/null -w "HTTPS %{http_code}, %{size_download} bytes\n" https://www.lab.test/index.html
log "Traffic 5: connection to a closed port (TCP 8080 -> RST)"
C curl -s -m 3 http://www.lab.test:8080/ ; echo "curl exit code: $?"
sleep 10
log "More traffic: ping + DNS again"
C ping -c 2 www.lab.test

log "Waiting for the capture to stop..."
wait $TS
log "Capture finished"
cat /tmp/t5tshark.log

log "Cleaning up lab"
pkill -f 'dnsmasq --no-daemon' ; pkill -f 'http.server 80' ; pkill -f 'openssl s_server'
ip netns del client; ip link del veth-host 2>/dev/null; rm -rf /etc/netns/client
ls -l "$PCAP"
