#!/bin/bash
# Generate self-signed certs for the demo (HTTP/2 requires TLS)
mkdir -p certs
openssl req -x509 -newkey rsa:2048 -keyout certs/server.key -out certs/server.crt \
  -days 365 -nodes -subj "/CN=localhost" 2>/dev/null
echo "Certificates generated in certs/"
