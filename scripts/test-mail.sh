#!/usr/bin/env bash
set -euo pipefail

echo "[*] Checking postfix status..."
systemctl status postfix --no-pager || true

echo
echo "[*] Sending test message..."
echo "Prueba relay Gmail desde Postfix" | mail -s "Test Wazuh Gmail Relay" youraccount@gmail.com

echo
echo "[*] Showing recent postfix logs..."
journalctl -u postfix -n 30 --no-pager || true
