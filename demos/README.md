# Client-Server Communication — 8 Demo Series

All demos run locally on macOS with Docker Desktop. Each proves a core concept from the guide.

---

## Quick Start (Any Demo)

```bash
cd demos/demo<N>-<name>
docker compose up --build
```

---

## Demo 1: TCP 3-Way Handshake
**Concept:** SYN → SYN-ACK → ACK  
**Location:** `demo1-tcp-handshake/`

```bash
# Terminal 1: Start the TCP server
docker compose up --build

# Terminal 2: Capture the handshake live
# (requires Wireshark installed, or use tcpdump on Mac)
sudo tcpdump -i lo0 port 9000 -nn -S &
echo "hello" | nc localhost 9000
```
**What to show on video:** The `[S]`, `[S.]`, `[.]` flags in tcpdump = SYN, SYN-ACK, ACK.

---

## Demo 2: TCP vs UDP Packet Loss
**Concept:** TCP retransmits lost packets, UDP drops them silently  
**Location:** `demo2-tcp-vs-udp/`

```bash
docker compose up --build -d
bash run_demo.sh
```
**What to show:** Round 1 (no loss): both get 1000. Round 2 (30% loss): TCP still 1000, UDP ~700.

---

## Demo 3: TLS Handshake
**Concept:** ClientHello → ServerHello → Certificate → Key Exchange  
**Location:** `demo3-tls-handshake/`

```bash
# No Docker needed — runs directly on Mac
bash run_demo.sh
```
**What to show:** Each TLS message printed by `openssl s_client`. Walk through each step.

---

## Demo 4: HTTP/1.1 vs HTTP/2 Waterfall
**Concept:** Sequential loading vs Multiplexing  
**Location:** `demo4-http1-vs-http2/`

```bash
bash generate_certs.sh
bash generate_images.sh
docker compose up --build
```
- Open `http://localhost:8081` in Chrome (HTTP/1.1)
- Open `https://localhost:8082` in Chrome (HTTP/2) — accept the self-signed cert warning

**What to show:** DevTools → Network tab. The HTTP/1.1 waterfall shows a staircase. HTTP/2 shows parallel bars.

---

## Demo 5: Keep-Alive Performance
**Concept:** Connection reuse vs new TCP connection per request  
**Location:** `demo5-keep-alive/`

```bash
docker compose up --build -d
docker compose exec client python benchmark.py server
```
**What to show:** Keep-Alive is 2-5x faster. The time saved is pure TCP handshake overhead.

---

## Demo 6: WebSocket Real-Time Chat
**Concept:** Full-duplex push — server sends data without being asked  
**Location:** `demo6-websocket-chat/`

```bash
docker compose up --build
```
- Open `http://localhost:8080` in 2+ browser tabs
- Type in one tab — message instantly appears in all tabs

**What to show:** DevTools → Network → WS tab shows `101 Switching Protocols` and live message frames.

---

## Demo 7: REST vs GraphQL
**Concept:** Over-fetching (REST) vs precise queries (GraphQL)  
**Location:** `demo7-rest-vs-graphql/`

```bash
docker compose up --build
```
- Open `http://localhost:5001` in browser
- Click both buttons to compare

**What to show:** REST returns 16 fields + needs 2 requests. GraphQL returns 3 fields in 1 request.

---

## Demo 8: gRPC vs REST Benchmark
**Concept:** Protobuf binary (gRPC) vs JSON text (REST) speed  
**Location:** `demo8-grpc-vs-rest/`

```bash
docker compose up --build
```
The benchmark auto-runs: 5000 requests to each server, prints the comparison.

**What to show:** gRPC req/sec vs REST req/sec — gRPC wins due to binary serialization + HTTP/2.

---

## Suggested YT Recording Order

| Ep | Demo | Duration | Core Lesson |
|----|------|----------|-------------|
| 1 | TCP Handshake | 5 min | How connections start |
| 2 | TCP vs UDP | 5 min | Reliability vs speed |
| 3 | TLS Handshake | 5 min | How HTTPS encrypts |
| 4 | HTTP/1.1 vs HTTP/2 | 8 min | Multiplexing payoff |
| 5 | Keep-Alive | 5 min | Connection reuse savings |
| 6 | WebSocket Chat | 8 min | Full-duplex push |
| 7 | REST vs GraphQL | 8 min | Data efficiency |
| 8 | gRPC vs REST | 8 min | Microservice speed |
