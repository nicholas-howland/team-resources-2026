#!/usr/bin/env python3

from scapy.all import sniff, IP, TCP
import subprocess
from collections import defaultdict
from datetime import datetime, timedelta
import sys
import os


def does_rule_exist(ip):
    """Check if a DROP rule for the given IP already exists"""
    result = subprocess.run(["iptables", "-C", "INPUT", "-s", ip, "-j", "DROP"],
                            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    return result.returncode == 0

def block_ip(ip):
    """Block an ip address that is passed to the function, uses does_rule_exsist to see if rule already exists"""
    if ip not in BLOCKED_IPS:
        if not does_rule_exist(ip):
            print(f"[{datetime.now()}] Blocking IP: {ip}")
            subprocess.run(["iptables", "-A", "INPUT", "-s", ip, "-j", "DROP"])
        else:
            print(f"[{datetime.now()}] IP {ip} is already blocked.")
        BLOCKED_IPS.add(ip)

def monitor_packet(packet):
    if packet.haslayer(TCP) and packet.haslayer(IP):
        ip_src = packet[IP].src
        tcp_dport = packet[TCP].dport

        if tcp_dport == PORT_TO_MONITOR:
            now = datetime.now()
            connection_attempts[ip_src].append(now)
            connection_attempts[ip_src] = [t for t in connection_attempts[ip_src] if now - t <= INTERVAL]

            if len(connection_attempts[ip_src]) >= THRESHOLD:
                block_ip(ip_src)

try:
  INTERFACE = sys.argv[1]
  PORT_TO_MONITOR = sys.argv[2]
  try:
    THRESHOLD = int(sys.argv[3])
  except:
    THRESHOLD=1
  INTERVAL = timedelta(seconds=1)
  BLOCKED_IPS = set()
  connection_attempts = defaultdict(list)
  print(f"[*] Monitoring port {PORT_TO_MONITOR} for scan attempts...")
  sniff(filter=f"tcp port {PORT_TO_MONITOR}", iface=INTERFACE, prn=monitor_packet, store=False)
except Exception as e:
  print(e)
  print("Useage: scan-shutdown.py <interface-to-listen-through> <tcp-port-to-monitor> <syn-threshold>")
  print("  This utility should be used to listen for incoming scans and should be set up to listen on a")
  print("  port that is not in use. The syn-threshold is the number of syn packets that will be heard ");
  print("  before the IP is blocked. This utility should be run as sudo or with root privs")
