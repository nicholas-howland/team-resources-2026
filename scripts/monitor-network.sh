#!/bin/bash
# From: https://gitlab.com/c2-games/blueteam-resources/-/blob/main/resources/northeast-lakeview-college/scripts/network_monitor.sh?ref_type=heads
# network_monitor.sh - Monitor active connections
# Usage: sudo ./network_monitor.sh

LOG="/var/log/net_monitor.log"

echo "=== Active Connections ===" | tee -a "$LOG"
ss -tunap | tee -a "$LOG"

echo "=== Listening Ports ===" | tee -a "$LOG"
ss -tlnp | tee -a "$LOG"

echo "=== ARP Table ===" | tee -a "$LOG"
arp -n | tee -a "$LOG"
