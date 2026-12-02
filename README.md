# 🛡️ QUANT: Post-Quantum Cryptography (PQC) Secure Communication Platform

<div align="center">

![Python](https://img.shields.io/badge/Python-3.10%20%7C%203.11%20%7C%203.12%20%7C%203.13-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-3.0%2B-000000?style=for-the-badge&logo=flask&logoColor=white)
![Socket.IO](https://img.shields.io/badge/Socket.IO-Real--Time%20E2EE-010101?style=for-the-badge&logo=socket.io&logoColor=white)
![NIST PQC](https://img.shields.io/badge/NIST%20PQC-FIPS%20203%20%2F%20204%20%2F%20205-00C853?style=for-the-badge)
![liboqs](https://img.shields.io/badge/liboqs-Bundled%20C%20Binaries%20(x64)-00E5FF?style=for-the-badge)
![Security](https://img.shields.io/badge/Security-Quantum--Proof%20End--to--End-FF3D00?style=for-the-badge)

<p align="center">
  <b>A full-stack, quantum-resistant secure communication suite (Real-Time Chat, Encrypted Mail, File Vault, Live Cyber-Attack Lab & Microsecond Benchmarking Engine) powered by genuine NIST Post-Quantum Cryptography via Open Quantum Safe (<code>liboqs</code>).</b>
</p>

[Overview](#-1-minute-overview-why-quant-exists) • [System Architecture](#️-system-architecture) • [Project Structure](#-project-structure) • [Cryptographic Suite](#-cryptographic-suite--standards) • [Features](#-key-platform-features) • [API & WebSockets](#-api--websocket-overview) • [Quick Start](#-how-to-run-this-project) • [Testing & Attack Lab](#-testing--red-team-simulations)

</div>

---

## 📖 1-Minute Overview: Why QUANT Exists

Today's internet relies heavily on **RSA** and **ECC (Elliptic Curve Cryptography)** to protect private chats, emails, and financial transfers. While classical supercomputers cannot break these algorithms quickly, large-scale **Quantum Computers** running **Shor's Algorithm** can solve Integer Factorization and Discrete Logarithm problems in polynomial time $\mathcal{O}((\log N)^3)$.

This creates an immediate threat known as **"Harvest Now, Decrypt Later" (HNDL)**: attackers record encrypted traffic today and store it until quantum hardware matures enough to unlock it retroactively.

**QUANT** replaces vulnerable classical key exchanges and signatures with **NIST-standardized Post-Quantum Cryptography (PQC)** backed by native C binaries (`liboqs`) and hybrid dual-layer key establishment (`X25519 + ML-KEM-768`), protecting data against both classical hackers and future quantum computers.

| Security Dimension | 🔴 Classical Standard (RSA / ECC) | 🟢 QUANT Platform (Post-Quantum / Hybrid) |
| :--- | :--- | :--- |
| **Mathematical Hardness** | Prime factoring & elliptic curves | **Module-LWE Lattice Math (FIPS 203/204)** & **Stateless Hash Trees (FIPS 205)** |
| **Resistant to Shor's Algorithm?** | ❌ **No** — Broken in polynomial time | ✅ **Yes** — Quantum-resistant lattice & hash-based constructions |
| **Symmetric Defense vs Grover's** | AES-128 drops to $2^{64}$ quantum ops | ✅ **AES-256-GCM / ChaCha20-Poly1305** ($2^{128}$ quantum ops) |
| **Key Exchange Protection** | Single classical layer | ✅ **Hybrid Dual-Lock (`X25519 + ML-KEM` via `HKDF-SHA-384`)** |
| **Forward Secrecy & Replay** | Session-dependent | ✅ **Ephemeral session keys + Monotonic sequence replay filter** |

---

## 🏗️ System Architecture

QUANT uses a modular Flask + Flask-SocketIO + SQLAlchemy architecture paired with a C-native `liboqs` cryptographic engine and a real-time cyber-telemetry frontend:

```
┌────────────────────────────────────────────────────────────────────────────────────────┐
│                                CLIENT / FRONTEND LAYER                                 │
│  • Glassmorphic Cyber UI (templates/index.html, static/css/style.css, static/js/app.js)│
│  • Three.js 3D Quantum Flow Portal (static/js/quantum_flow.js & quantum_flow.css)      │
│  • Real-Time Socket.IO Client (Encrypted Chat, Handshake State Machine, Telemetry)     │
│  • Live Attack Lab Console & Microsecond Benchmark Visualizer                          │
└──────────────────────────────────────────┬─────────────────────────────────────────────┘
                                           │ HTTP/REST & WebSockets
                                           ▼
┌────────────────────────────────────────────────────────────────────────────────────────┐
│                              FLASK 3.x APPLICATION SERVER                              │
│                                                                                        │
│  ┌─────────────────┬─────────────────┬──────────────────┬───────────────────────────┐  │
│  │ Auth Blueprint  │  API Blueprint  │  Mail & Files    │  Keys & Audit Blueprints  │  │
│  │ /auth/*         │  /api/*         │  /api/mail/*     │  /api/keys/*              │  │
│  │ Bcrypt + Keygen │  Bench, Attacks │  /api/files/*    │  /api/audit/*             │  │
│  └─────────────────┴─────────────────┴──────────────────┴───────────────────────────┘  │
│  ┌──────────────────────────────────────────────────────────────────────────────────┐  │
│  │                    Flask-SocketIO Engine (app/chat/events.py)                    │  │
│  │  • Interactive Handshake (Classical / Modern Classical / PQC / Hybrid)           │  │
│  │  • Ephemeral X25519 + ML-KEM Exchange signed with ML-DSA-65                      │  │
│  │  • Monotonic Sequence Replay Defense & AEAD Tag Tamper Verification              │  │
│  │  • Group Chats, Disappearing Messages & Security Event Telemetry                 │  │
│  └──────────────────────────────────────────────────────────────────────────────────┘  │
└──────────────────────────────────────────┬─────────────────────────────────────────────┘
                                           │
         ┌─────────────────────────────────┴─────────────────────────────────┐
         ▼                                                                   ▼
┌─────────────────────────────────────────┐         ┌────────────────────────────────────┐
│      CORE CRYPTOGRAPHY ENGINE           │         │     PERSISTENCE & AUDIT LAYER      │
│      (app/crypto/)                      │         │     (app/models.py + SQLite)       │
│                                         │         │                                    │
│ • liboqs C Engine (app/crypto/bin/)     │         │ • Ciphertext-Only Message Storage  │
│   - ML-KEM-512 / 768 / 1024 (FIPS 203)  │         │ • Encrypted Email & .enc File Vault│
│   - ML-DSA-44 / 65 / 87 (FIPS 204)      │         │ • GroupChat, Preferences & Reports │
│   - SLH-DSA-PURE-SHA2-128S (FIPS 205)   │         │ • AuditLog & BenchmarkResult       │
│ • OpenSSL hazmat + Ascon                │         │ • UserSessionKey (ACTIVE/REVOKED)  │
│   - AES-256-GCM, ChaCha20-Poly1305      │         └────────────────────────────────────┘
│   - Ascon-128a (NIST SP 800-232)        │
│   - X25519, RSA-2048, HKDF-SHA-384      │
│   - SHA3-256 / 384 / 512 & SHAKE-256    │
└─────────────────────────────────────────┘
```

### 🔐 Handshake & Encrypted Messaging Flow

```
Alice (Initiator)                                               Bob (Responder)
      │                                                               │
      ├─────────── 1. initiate_handshake(peer_id, mode) ─────────────►│
      │            [Generates ephemeral X25519 & ML-KEM keypairs]     │
      │                                                               │
      │◄────────── 2. respond_handshake(...) ─────────────────────────┤
      │            [ML-KEM Encapsulation + X25519 DH]                 │
      │            [Signed with Bob's ML-DSA-65 private key]          │
      │                                                               │
      ├─────────── 3. complete_handshake(...) ───────────────────────►│
      │            [Verifies ML-DSA-65 signature]                     │
      │            [Decapsulates KEM + HKDF-SHA-384 key derivation]   │
      │                                                               │
      ▼                                                               ▼
   [ 🔑 SHARED 256-BIT SESSION KEY ACTIVATED ON BOTH ENDS ]
      │                                                               │
      ├─────────── 4. send_message(Ciphertext, IV, Tag, Sig) ────────►│
      │            [AES-256-GCM + AAD + ML-DSA Signature]             │
      │            [Checked against Monotonic Sequence Table]         │
```

---

## 📁 Project Structure

```text
POST-QUANT-COMMUNICATION/
│
├── run.py                                  # Server entry point (auto-frees port 5000, detects LAN IP, runs SocketIO)
├── requirements.txt                        # Python dependencies (Flask, SocketIO, cryptography, liboqs-python, bcrypt, etc.)
├── .env.example                            # Sample environment config (SECRET_KEY, DATABASE_URL, PORT)
├── .gitignore                              # Excludes .env, __pycache__, .pytest_cache, SQLite DBs, and vault uploads
├── INSTALL_DEPENDENCIES.bat                # Windows 1-click dependency installer
├── START_SERVER.bat                        # Windows 1-click server launcher
├── README.md                               # Project guide, architecture overview, and repository structure
├── DEEP_ARCHITECTURE_ANALYSIS.md           # In-depth cryptographic, threat-model, and module technical analysis
│
├── app/                                    # Core Flask + Socket.IO Application Package
│   ├── __init__.py                         # Application factory (init OQS DLL paths, SQLite auto-migration, Blueprints)
│   ├── config.py                           # Configuration & OQS_INSTALL_PATH / PATH setup for bundled liboqs DLLs
│   ├── models.py                           # SQLAlchemy ORM models (User, Message, Email, Attachment, GroupChat, AuditLog, etc.)
│   │
│   ├── auth/                               # Identity & Authentication Blueprint (/auth/*)
│   │   └── routes.py                       # Register (generates RSA, ML-DSA, SLH-DSA, X25519 keys), Login, Logout, Profile
│   │
│   ├── api/                                # Core REST API, Benchmarks & Cyber Attack Lab (/api/*)
│   │   └── routes.py                       # Primitives matrix, microsecond benchmarks, quantum effort estimator,
│   │                                       # 6 live attack simulators, chat history, groups, pin/archive/block/lock/report
│   │
│   ├── chat/                               # Real-Time Encrypted Messaging Engine (Socket.IO)
│   │   └── events.py                       # Handshake state machine, 1-to-1 & group encrypted messaging,
│   │                                       # replay sequence tracking, tamper verification, disappearing messages
│   │
│   ├── crypto/                             # Cryptographic Engine & Native Binaries
│   │   ├── pqc.py                          # NIST PQC via liboqs: ML-KEM (512/768/1024), ML-DSA (44/65/87), SLH-DSA
│   │   ├── hybrid.py                       # Hybrid X25519 + ML-KEM and legacy RSA + ML-KEM via HKDF-SHA-384
│   │   ├── symmetric.py                    # AES-256-GCM, ChaCha20-Poly1305, Ascon-128a, SHA3-256/384/512, SHAKE-256
│   │   ├── classical.py                    # RSA-2048 OAEP encryption & PSS signing (classical baseline)
│   │   ├── x25519_curve.py                 # Curve25519 Elliptic Curve Diffie-Hellman (X25519)
│   │   ├── key_derivation.py               # RFC 5869 HKDF-SHA-384 key derivation helper
│   │   └── bin/                            # Bundled Windows x64 Open Quantum Safe C binaries (liboqs.dll, oqs.dll)
│   │
│   ├── mail/                               # Quantum-Resistant Mail Blueprint (/api/mail/*)
│   │   └── mail_routes.py                  # Context-bound HKDF + AES-256-GCM encrypted emails & ML-DSA signatures
│   │
│   ├── files/                              # Secure Encrypted File Vault Blueprint (/api/files/*)
│   │   └── file_routes.py                  # Per-file AES-256-GCM encryption, master key wrapping, SHA3/SHAKE digests
│   │
│   ├── keys/                               # Key Management & Lifecycle Blueprint (/api/keys/*)
│   │   └── key_routes.py                   # Public key directory, identity key suite rotation, session key revocation
│   │
│   ├── audit/                              # Security Audit Blueprint (/api/audit/*)
│   │   └── audit_routes.py                 # Retrieves recent tamper-evident security and attack audit logs
│   │
│   ├── templates/
│   │   └── index.html                      # Single-page Cyber UI (Chat, Mail, Vault, Attack Lab, Benchmarks, Telemetry)
│   │
│   └── static/                             # Frontend Assets
│       ├── css/
│       │   ├── style.css                   # Glassmorphic Cyber Night/Day theme & responsive layout
│       │   └── quantum_flow.css            # Styling for the 3D Quantum Flow entry portal
│       ├── js/
│       │   ├── app.js                      # Frontend controller (Socket.IO, encryption modes, attack lab, UI state)
│       │   ├── quantum_flow.js             # Three.js WebGL 3D Quantum Portal & Web Audio synthesizer
│       │   └── lucide.min.js               # Local Lucide icon bundle
│       └── img/
│           └── pqc_logo.jpg                # Platform branding asset
│
├── tests/                                  # Automated Pytest & Unittest Verification Suite (26 tests)
│   ├── test_crypto.py                      # Unit tests for ML-KEM, ML-DSA, SLH-DSA, X25519, RSA, AES-GCM, ChaCha20, Ascon, SHA3
│   ├── test_real_crypto_attacks.py         # Tests wrong-key InvalidTag, bit-flip tampering, ML-DSA forgery & replay filter
│   ├── test_integration.py                 # End-to-end flow: Register → Login → Mail → File Vault → Benchmarks
│   ├── test_interactive_handshake.py       # Interactive Socket.IO handshake & session key derivation tests
│   ├── test_group_and_delete.py            # Group creation, membership, message deletion, and history clearing
│   └── test_chat_advanced_features.py      # Pin, archive, block, chat PIN lock/unlock, and chat info endpoints
│
├── Red-Team & Verification Scripts/        # Standalone CLI Security Demonstrations (Root Directory)
│   ├── hacker_terminal_exploit.py          # Interactive Red-Team exploit lab demonstrating real cryptographic defenses
│   ├── simulate_real_hacker_attacks.py     # 6-vector automated penetration simulation (Sniffing, Tamper, Replay, MITM, DB, Shor)
│   └── test_bruteforce_and_entropy.py      # Shannon entropy validation, zero-plaintext check & AES-256 brute-force test
│
├── Documentation, Reports & Explainer Media/
│   ├── Post_Quantum_Cryptography_Platform_Complete_Architecture_Report.pdf
│   ├── TECHFINIX26_PQC_PROJECT_EXPO.pdf
│   ├── QUANT_1Min_Explainer_Video.html     # Interactive HTML5 1-minute explainer presentation
│   ├── QUANT_60s_Explainer_Video.mp4       # Rendered 60-second MP4 explainer video
│   ├── QUANT_Animated_Workflow_Bits.html   # Animated bit-level workflow visualization
│   ├── video_assets/                       # Scene frames for explainer video generation
│   ├── generate_pdf_report.py              # ReportLab generator for architecture PDF report
│   ├── generate_techfinix_pqc_pdf.py       # Expo poster PDF generator
│   ├── generate_techfinix_pqc_word_document.py # Word (.docx) full technical report generator
│   ├── build_video_player.py               # HTML5 explainer player builder
│   └── generate_mp4_video.py               # H.264 MP4 video + TTS voiceover generator
│
└── liboqs_extracted/                       # Extracted MinGW64 Open Quantum Safe runtime libraries
```

---

## 🧮 Cryptographic Suite & Standards

QUANT executes genuine cryptographic operations (no mocked math) via `liboqs` (`0.16+`) and Python `cryptography`:

| Category | Algorithm / Primitive | Standard | Security Role in QUANT |
| :--- | :--- | :--- | :--- |
| **Post-Quantum KEM** | `ML-KEM-512` / `768` / `1024` (Kyber) | **NIST FIPS 203** | Quantum-resistant key encapsulation (Levels 1, 3, 5) |
| **Post-Quantum Sig** | `ML-DSA-44` / `65` / `87` (Dilithium) | **NIST FIPS 204** | Quantum-resistant identity & message authentication |
| **Hash-Based Sig** | `SLH-DSA-PURE-SHA2-128S` (SPHINCS+) | **NIST FIPS 205** | Stateless hash-based signature backup |
| **Hybrid Exchange** | `X25519 + ML-KEM` + `HKDF-SHA-384` | **RFC 5869 / Hybrid** | Dual-lock protection (classical + post-quantum) |
| **Symmetric AEAD** | `AES-256-GCM`, `ChaCha20-Poly1305` | **NIST SP 800-38D / RFC 8439** | Authenticated payload encryption with 16-byte tag & AAD |
| **Lightweight AEAD** | `Ascon-128a` | **NIST SP 800-232** | Lightweight authenticated encryption benchmark/cipher |
| **Hashing & KDF** | `SHA3-256/384/512`, `SHAKE-256`, `HKDF` | **NIST FIPS 202 / RFC 5869** | File integrity verification & session key expansion |
| **Classical Baseline** | `RSA-2048` (OAEP / PSS), `X25519` | **PKCS#1 v2.2 / RFC 7748** | Side-by-side comparison against PQC |

---

## 🚀 Key Platform Features

* 💬 **Real-Time Quantum Chat & Group Channels:** End-to-end encrypted 1-to-1 and group messaging over Socket.IO with selectable security modes (`Classical`, `Modern Classical`, `PQC`, `Hybrid`) and NIST Levels (1, 3, 5).
* 🔒 **Advanced Chat Privacy Controls:** Pin chats, archive conversations, block/report users, set disappearing message timers (`disappearing_days`), lock individual chats with a 4-digit PIN, and trigger screenshot attempt alerts.
* 📬 **Quantum-Resistant Mail:** Encrypted `@pqc.local` messaging with context-bound HKDF session keys, AES-256-GCM body encryption, and ML-DSA-65 / RSA-PSS signatures.
* 📁 **Zero-Knowledge Encrypted File Vault:** Every uploaded file (`pdf`, `docx`, `xlsx`, `pptx`, `txt`, `png`, `jpg`, `gif`, `zip` up to 25 MB) gets a fresh 256-bit random key wrapped by the vault master key, stored strictly as ciphertext `.enc` files on disk with `SHA3-256`, `SHA3-512`, or `SHAKE-256` integrity digests.
* 🔬 **Live 6-Vector Cyber Attack Simulator:** Demonstrates real mathematical defenses against:
  1. Unencrypted Baseline Sniffing
  2. Wrong-Key Decryption (`InvalidTag`)
  3. Ciphertext Bit-Flip Tampering
  4. ML-DSA Signature Forgery
  5. Monotonic Sequence Replay Injection
  6. Man-in-the-Middle (MITM) Handshake Substitution
* 📊 **Microsecond Benchmarking & Quantum Effort Estimator:** Benchmarks KeyGen, Encap/Encrypt, Decap/Decrypt, and Sign/Verify across classical and quantum primitives and estimates logical/physical qubits required for Shor/Grover attacks.
* 🔑 **Key Directory, Rotation & Audit Trail:** Browse user public keys, rotate your entire cryptographic identity suite (automatically revoking old `UserSessionKey` records), and inspect `AuditLog` entries.

---

## 🔌 API & WebSocket Overview

### REST Blueprints
* **`/auth/*`** — `/register`, `/login`, `/logout`, `/me`, `/profile`
* **`/api/*`** — `/users`, `/crypto/primitives`, `/crypto/test_primitive`, `/crypto/encrypt_message`, `/crypto/quantum-effort`, `/benchmarks`, `/benchmarks/run`, `/network/status`, `/network/packets`, `/attack/*`, `/groups`, `/chat/history`, `/chat/message/<id>`, `/chat/preferences/*`, `/chat/report`, `/chat/info`
* **`/api/mail/*`** — `/send`, `/inbox`, `/sent`, `/read/<mail_id>`
* **`/api/files/*`** — `/upload`, `/list`, `/download/<file_id>`
* **`/api/keys/*`** — `/directory`, `/rotate`, `/sessions`
* **`/api/audit/*`** — `/logs`

### Socket.IO Real-Time Events (`app/chat/events.py`)
* **Presence & Rooms:** `connect`, `register_session`, `disconnect`, `heartbeat`, `get_online_users`, `join_chat`, `create_group`, `join_group`
* **Interactive PQC Handshake:** `initiate_handshake`, `accept_handshake`, `decline_handshake`, `respond_handshake`, `complete_handshake`, `check_session_status`
* **Messaging & Security:** `send_message`, `send_unencrypted_message`, `send_group_message`, `delete_message`, `screenshot_attempt`

### Database Models (`app/models.py`)
`User` • `Message` • `Email` • `Attachment` • `GroupChat` • `GroupMember` • `AuditLog` • `BenchmarkResult` • `UserSessionKey` • `UserChatPreference` • `UserReport`

---

## 💻 How to Run This Project

### 📋 Prerequisites
* **Windows 10/11** (bundled `liboqs` x64 DLLs included in `app/crypto/bin/`) or Linux/macOS with `liboqs` installed
* **Python 3.10 – 3.13** (with **"Add Python to PATH"** enabled on Windows)

### ⚡ Step 1: Clone the Repository
```bash
git clone https://github.com/callerboom/POST-QUANT-COMMUNICATION.git
cd POST-QUANT-COMMUNICATION
```

### ⚡ Step 2: Install Dependencies
On Windows, double-click **`INSTALL_DEPENDENCIES.bat`**, or run via terminal:
```bash
pip install -r requirements.txt
```
*(Optional: copy `.env.example` to `.env` to customize `SECRET_KEY`, `DATABASE_URL`, or `PORT`.)*

### ⚡ Step 3: Start the Server
On Windows, double-click **`START_SERVER.bat`**, or run:
```bash
python run.py
```
Open your browser and visit:
* **Local Access:** `http://localhost:5000`
* **LAN / Mobile Access:** Use the local Wi-Fi IP printed in the startup banner (e.g., `http://192.168.x.x:5000`) to test live encrypted chat across multiple devices on the same network.

---

## 🧪 Testing & Red-Team Simulations

### Run the Automated Test Suite
Run all 26 unit, integration, handshake, and attack-defense tests:
```bash
python -m pytest tests -v
```

### Run Standalone Red-Team Security Scripts
```bash
# Interactive Red-Team exploit console
python hacker_terminal_exploit.py

# Automated 6-vector cyber attack & defense audit
python simulate_real_hacker_attacks.py

# Shannon entropy, zero-plaintext leak & AES-256 brute-force feasibility test
python test_bruteforce_and_entropy.py
```

---

## 📜 Standards & Compliance

* **NIST FIPS 203:** ML-KEM (Module-Lattice-Based Key-Encapsulation Mechanism)
* **NIST FIPS 204:** ML-DSA (Module-Lattice-Based Digital Signature Standard)
* **NIST FIPS 205:** SLH-DSA (Stateless Hash-Based Digital Signature Standard)
* **NIST FIPS 202:** SHA-3 & SHAKE Extendable-Output Functions
* **NIST SP 800-232:** Ascon-128a Lightweight Authenticated Encryption
* **RFC 5869:** HKDF (HMAC-based Extract-and-Expand Key Derivation Function)

---

<div align="center">
  <b>Built for Next-Generation Cybersecurity &amp; Quantum-Resistant Communication.</b>
</div>
