# Secure UDP Notification System

A reliable, encrypted notification server built over UDP — with acknowledgments, retransmission, and multi-client support.

---

## Overview

UDP is fast but unreliable. This project layers **security and reliability on top of UDP** by implementing:

- **Fernet (AES) encryption** — all messages are encrypted end-to-end
- **ACK + sequence numbers** — server tracks which clients received which packets
- **Timeout-based retransmission** — dropped packets are re-sent automatically
- **Multi-threaded concurrency** — scales to 50+ simultaneous clients

---

## Project Structure

```
CN Project/
├── server/
│   ├── server.py              # Main server — sends notifications, tracks ACKs
│   ├── client_manager.py      # Manages connected client registry
│   └── retransmission.py      # Timeout and retry logic
├── security/
│   └── encryption.py          # Fernet encrypt/decrypt helpers
├── tests/
│   ├── multi_client_script.py # Spawns N concurrent clients
│   └── packet_loss_simulator.py # Randomly drops ACKs to simulate loss
└── README.md
```

---

## Getting Started

### Install dependencies

```bash
pip install cryptography
```

### Run the server

```bash
python -m server.server
```

### Run clients (in a separate terminal)

```bash
python -m tests.multi_client_script
# Enter number of clients when prompted (e.g. 5, 20, 50)
```

Once clients are connected, type a notification message into the server terminal and press Enter to broadcast it.

---

## How It Works

```
Server                          Clients
  |                                |
  |── encrypted notification ─────>|  (with seq no.)
  |                                |── decrypt & process
  |<── ACK (seq no.) ─────────────|
  |                                |
  |  [if no ACK within timeout]    |
  |── retransmit ─────────────────>|
```

1. Server broadcasts an encrypted, sequenced message to all subscribed clients
2. Each client decrypts the message and sends an ACK with the sequence number
3. If the server doesn't receive an ACK within the timeout window, it retransmits
4. Latency and throughput are logged in real time

---

## Performance Results

Tests run on localhost with simulated ACK drops.

| Clients | Packet Loss | Avg Latency (sec) | Throughput (msg/sec) |
| ------- | ----------- | ----------------- | -------------------- |
| 5       | 0.0         | 0.053             | 1.00                 |
| 5       | 0.2         | 0.052             | 0.90                 |
| 5       | 0.4         | 0.075             | 0.80                 |
| 5       | 0.6         | 0.058             | 0.75                 |
| 20      | 0.2         | 0.057             | 3.36                 |
| 50      | 0.2         | 0.068             | 8.50                 |

**Key observations:**

- Throughput scales linearly with client count — 50 clients achieve 8.5× the throughput of 5 clients at the same packet loss rate
- Latency stays under 0.1 sec across all configurations, demonstrating the efficiency of the threaded ACK handler
- Since packet loss is simulated by dropping ACKs (not delaying them), latency does not increase monotonically with loss rate — retransmission overhead only appears when the server timeout fires

---

## Limitations

- No congestion control — the server does not back off under load
- UDP does not guarantee packet ordering; sequence numbers handle this partially but out-of-order delivery is possible at high loss rates
- All tests run on localhost; real-network latency will be higher

---

## Possible Extensions

- **DTLS** — replace bare UDP with Datagram TLS for a proper secure handshake
- **Congestion control** — implement AIMD or similar backoff
- **Async I/O** — replace threads with `asyncio` for better scalability at high client counts
- **Persistent subscriptions** — store client registry across server restarts

---

## Technologies

- Python — `socket`, `threading`
- UDP sockets
- [Fernet encryption](https://cryptography.io/en/latest/fernet/) (`cryptography` library)
