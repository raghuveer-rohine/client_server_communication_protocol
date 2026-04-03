#!/bin/bash
# =============================================================
# DEMO 2: TCP vs UDP — Packet Loss Under Network Degradation
# =============================================================
# WHAT THIS PROVES:
#   - TCP retransmits lost packets → 100% delivery (but slower)
#   - UDP drops lost packets silently → faster but data lost
#
# HOW TO RUN:
#   1. docker compose up --build -d
#   2. bash run_demo.sh
# =============================================================

set -e

echo "=============================================="
echo "  DEMO 2: TCP vs UDP Packet Loss"
echo "=============================================="

echo ""
echo "--- ROUND 1: Normal Network (no packet loss) ---"
docker compose exec client python client.py server
sleep 3

echo ""
echo "--- ROUND 2: Simulating 30% Packet Loss on Server ---"
docker compose exec server tc qdisc add dev eth0 root netem loss 30%
echo "[NETWORK] 30% packet loss applied to server's network interface."
echo ""
sleep 1

docker compose exec client python client.py server
sleep 6

echo ""
echo "--- Removing packet loss simulation ---"
docker compose exec server tc qdisc del dev eth0 root netem 2>/dev/null || true

echo ""
echo "=============================================="
echo "  WHAT YOU SHOULD OBSERVE:"
echo "  Round 1: TCP and UDP both deliver ~1000 packets"
echo "  Round 2: TCP still delivers 1000 (but slower)"
echo "           UDP delivers only ~700 (30% LOST silently)"
echo "=============================================="
