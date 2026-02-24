#!/bin/bash
SECRETKEYFILE="secret_key.txt"
JWTSECRETKEYFILE="jwt_secret_key.txt"
openssl rand -hex 32 > "$SECRETKEYFILE"
openssl rand -hex 32 > "$JWTSECRETKEYFILE"

chmod 600 "$SECRETKEYFILE" "$JWTSECRETKEYFILE"