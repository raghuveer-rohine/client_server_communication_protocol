#!/bin/bash
# =============================================================
# DEMO 3: TLS Handshake — Step by Step
# =============================================================
# WHAT THIS PROVES:
#   The TLS handshake is a multi-step negotiation:
#   ClientHello → ServerHello → Certificate → Key Exchange → Finished
#
# NO DOCKER NEEDED — uses openssl on your Mac directly.
#
# HOW TO RUN: bash run_demo.sh
# =============================================================

set -e

echo "=============================================="
echo "  DEMO 3: TLS Handshake — Live on google.com"
echo "=============================================="
echo ""
echo "We will connect to google.com:443 and show every TLS message."
echo "Watch for these steps:"
echo "  1. ClientHello        (We tell Google which ciphers we support)"
echo "  2. ServerHello        (Google picks a cipher)"
echo "  3. Certificate        (Google sends its SSL certificate)"
echo "  4. ServerKeyExchange  (Key exchange begins)"
echo "  5. Finished           (Encryption activated!)"
echo ""
echo "Press Ctrl+C to stop after the handshake completes."
echo "=============================================="
echo ""

# -msg shows every TLS protocol message
# -brief shows a concise summary at the end
# -connect establishes the connection
echo | openssl s_client -connect google.com:443 -msg -brief 2>&1 | head -80

echo ""
echo "=============================================="
echo "  BONUS: Certificate details"
echo "=============================================="
echo ""

echo | openssl s_client -connect google.com:443 2>/dev/null | openssl x509 -noout -subject -issuer -dates

echo ""
echo "=============================================="
echo "  WHAT YOU JUST SAW:"
echo "  1. ClientHello → your machine proposed ciphers"
echo "  2. ServerHello → Google chose TLS_AES_256_GCM_SHA384 (or similar)"
echo "  3. Certificate → Google proved its identity"
echo "  4. Key Exchange → Both sides created a shared secret"
echo "  5. All data after this point is ENCRYPTED"
echo ""
echo "  This entire handshake took ~100-200ms."
echo "  That is why Keep-Alive matters — you don't want to"
echo "  repeat this expensive math on every single HTTP request!"
echo "=============================================="
