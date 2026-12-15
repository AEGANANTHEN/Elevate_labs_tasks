#!/usr/bin/env bash
# firewall_lab.sh - Task 4 UFW lab (Ubuntu). Run as root:  sudo bash firewall_lab.sh | tee firewall-session.log
#
# Lab layout
#   Server = this machine, lab interface veth-host 10.44.0.1  (runs sshd on 22 and a test TCP listener on 23)
#   Client = network namespace "client", interface veth-client 10.44.0.2  (acts as a remote computer)
# Traffic from the client enters the server through veth-host, so it passes the INPUT chain and UFW.
# (Connections to 127.0.0.1 would not work as a test: UFW always allows the loopback interface.)

set -u
SERVER=10.44.0.1
CLIENT_NS=client

run()    { echo "root@ubuntu-lab:~# $*"; eval "$@" 2>&1; echo; }
client() { echo "client\$ $*"; ip netns exec "$CLIENT_NS" bash -c "$*" 2>&1; echo; }
step()   { echo; echo "================================================================"; echo "== $*"; echo "================================================================"; }

test_ports() {
  client "timeout 6 telnet $SERVER 23 </dev/null; echo \"[telnet exit code: \$?]\""
  client "nc -zv -w 3 $SERVER 23; echo \"[nc exit code: \$?]\""
  client "nc -zv -w 3 $SERVER 22; echo \"[nc exit code: \$?]\""
}

step "0. LAB SETUP (client namespace + services to test)"
run "grep PRETTY_NAME /etc/os-release; uname -r"
run "ip netns add $CLIENT_NS"
run "ip link add veth-host type veth peer name veth-client"
run "ip link set veth-client netns $CLIENT_NS"
run "ip addr add $SERVER/24 dev veth-host && ip link set veth-host up"
run "ip netns exec $CLIENT_NS ip addr add 10.44.0.2/24 dev veth-client"
run "ip netns exec $CLIENT_NS ip link set veth-client up; ip netns exec $CLIENT_NS ip link set lo up"
run "mkdir -p /run/sshd && /usr/sbin/sshd"
run "(nohup nc -lk -p 23 >/dev/null 2>&1 &) ; sleep 1"
run "ss -tlnp | grep -E ':(22|23) '"

step "1. OPEN THE FIREWALL TOOL (UFW) - hint 1"
run "ufw version | head -1"

step "2. LIST CURRENT FIREWALL RULES - hint 2"
run "ufw status verbose"
run "iptables -S INPUT"

step "BASELINE TEST: firewall inactive, connect from client to ports 23 and 22"
test_ports

step "3. ADD RULES: allow SSH 22 (hint 5) and block inbound Telnet 23 (hint 3)"
echo "# Lab note: incoming policy is set to ALLOW only during this test, so that blocking port 23"
echo "# can be shown to be caused by the deny rule itself and not by the default policy."
run "ufw default allow outgoing"
run "ufw default allow incoming"
run "ufw allow 22/tcp comment 'Allow SSH'"
run "ufw deny 23/tcp comment 'Block Telnet (test rule)'"
run "ufw --force enable"
run "ufw status numbered"
run "ufw status verbose"
run "cat /etc/ufw/user.rules | sed -n '/### RULES ###/,/### END RULES ###/p'"
run "cp /etc/ufw/user.rules /tmp/user.rules.with-block-23"

step "4. TEST THE RULE: connect from client to port 23 (should fail) and 22 (should work) - hint 4"
test_ports
run "iptables -L ufw-user-input -n -v"

step "6. REMOVE THE TEST BLOCK RULE - hint 6"
run "ufw status numbered"
run "ufw --force delete deny 23/tcp"
run "ufw status numbered"

step "RE-TEST after removing the block rule (port 23 should connect again)"
test_ports

step "RESTORE ORIGINAL STATE (firewall back to inactive, defaults restored)"
run "ufw --force reset | grep -v Backing"
run "ufw default deny incoming; ufw default allow outgoing"
run "ufw status verbose"

step "CLEAN UP LAB"
run "pkill -f 'nc -lk -p 23'; pkill -x sshd; ip netns del $CLIENT_NS; ip link del veth-host 2>/dev/null; echo lab removed"
run "date -u '+Session finished: %Y-%m-%d %H:%M:%S UTC'"
