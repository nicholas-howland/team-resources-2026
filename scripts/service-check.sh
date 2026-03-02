#!/bin/bash
# From: https://gitlab.com/c2-games/blueteam-resources/-/blob/main/resources/northeast-lakeview-college/scripts/service_check.sh?ref_type=heads
# service_check.sh - Verify and restart critical services
# Usage: sudo ./service_check.sh

SERVICES=("ssh" "apache2" "vsftpd" "named" "mysql")

for svc in "${SERVICES[@]}"; do
    if systemctl is-active --quiet "$svc"; then
        echo "[OK] $svc is running"
    else
        echo "[WARN] $svc is down - attempting restart..."
        systemctl restart "$svc" && echo "[OK] $svc restarted" || echo "[FAIL] $svc failed to restart"
    fi
done
