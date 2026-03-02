#!/bin/bash
# From: https://gitlab.com/c2-games/blueteam-resources/-/blob/main/resources/northeast-lakeview-college/scripts/backup.sh?ref_type=heads
# backup.sh - Backup critical system configs
# Usage: sudo ./backup.sh

BACKUP_DIR="/backups/$(date +%Y%m%d_%H%M%S)"
mkdir -p "$BACKUP_DIR"

# Add in Critical Configurations to back up here

cp /etc/passwd "$BACKUP_DIR/"
cp /etc/shadow "$BACKUP_DIR/"
cp /etc/group "$BACKUP_DIR/"
cp -r /etc/ssh/ "$BACKUP_DIR/ssh/"
cp -r /var/www/html/ "$BACKUP_DIR/webroot/" 2>/dev/null

echo "Backup saved to $BACKUP_DIR"
