#!/bin/bash
# =============================================================
# DEMO 1: TCP 3-Way Handshake Visualization
# =============================================================
# WHAT THIS PROVES: Every TCP connection starts with SYN → SYN-ACK → ACK
#
# PREREQUISITES: Docker Desktop running
#
# HOW TO DEMO (for YT recording):
#   Terminal 1: docker compose up --build
#   Terminal 2: Run this script to capture packets and make a connection
# =============================================================

set -e

echo "=============================================="
echo "  DEMO 1: TCP 3-Way Handshake"
echo "=============================================="
echo ""
echo "Step 1: Starting packet capture on port 9000..."
echo "        (capturing in background for 10 seconds)"
echo ""

# Capture TCP packets on port 9000 for 10 seconds
sudo tcpdump -i lo0 port 9000 -c 20 -nn -S &
TCPDUMP_PID=$!
sleep 2

echo ""
echo "Step 2: Making a TCP connection to the server..."
echo "        Watch for: SYN → SYN-ACK → ACK"
echo ""

# Connect to the TCP server
echo "GET / HTTP/1.0" | nc localhost 9000

sleep 3

echo ""
echo "=============================================="
echo "  WHAT YOU JUST SAW:"
echo "  1. [S]  = SYN       (Client → Server: 'I want to connect')"
echo "  2. [S.] = SYN-ACK   (Server → Client: 'OK, I'm ready too')"
echo "  3. [.]  = ACK       (Client → Server: 'Great, let's go')"
echo "  4. [P.] = PSH-ACK   (Data transfer)"
echo "  5. [F.] = FIN-ACK   (Connection teardown)"
echo "=============================================="

# Cleanup
kill $TCPDUMP_PID 2>/dev/null || true
