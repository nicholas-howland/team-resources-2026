#!/bin/bash
# From: https://gitlab.com/c2-games/blueteam-resources/-/blob/main/resources/northeast-lakeview-college/scripts/user_audit.sh?ref_type=heads
# user_audit.sh - Audit local user accounts
# Usage: sudo ./user_audit.sh

echo "=== Local Users ==="
cut -d: -f1,3 /etc/passwd | awk -F: '$2 >= 1000 && $2 < 65534'

echo "=== Sudo/Admin Users ==="
getent group sudo wheel 2>/dev/null | cut -d: -f4

echo "=== Users with Login Shell ==="
grep -v '/nologin\|/false' /etc/passwd | cut -d: -f1

echo "=== Last Logins ==="
last -n 10
