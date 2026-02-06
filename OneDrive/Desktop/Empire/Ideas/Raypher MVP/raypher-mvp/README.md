# RAYPHER: The Unstealable Bot

> Identity Bound to Physics, Not Software

## Overview

RAYPHER proves that AI agent identity can be bound to physical hardware, not software. By leveraging TPM 2.0, we eliminate the "stolen credential" attack vector that plagues traditional identity systems.

## Features

### 1. Silicon-Bound Identity

TPM-sealed secrets that **only work on specific hardware**. Copy the code to another machine? It won't work.

### 2. Behavioral Firewall

Real-time trust scoring that detects and blocks anomalous behavior. Spam attacks? Blocked after 5 requests.

### 3. Panic Protocol

Automatic zeroization on hardware mismatch. If someone tries to unseal on wrong hardware, all cryptographic material self-destructs.

## Quick Start

### Prerequisites

- Azure VM with **Trusted Launch** (vTPM enabled)
- Ubuntu 22.04 LTS
- Python 3.8+

### Installation

```bash
# Clone repository
git clone https://github.com/YOUR_ORG/raypher-mvp.git
cd raypher-mvp

# Install TPM tools (on Azure VM)
sudo apt-get update
sudo apt-get install -y tpm2-tools

# Install Python dependencies
pip install -r requirements.txt
```

### Seal Your First Secret

```bash
cd silicon-identity
chmod +x seal_secret.sh
./seal_secret.sh "MY_SECRET_TOKEN"
```

### Verify Identity

```bash
python3 unseal_identity.py
# Output: [✓ IDENTITY VERIFIED]
```

### Run the Agent

```bash
cd ..
python3 raypher_agent.py
```

## Architecture

```
raypher-mvp/
├── silicon-identity/     # TPM seal/unseal scripts
│   ├── seal_secret.sh    # Seal secret to TPM
│   └── unseal_identity.py # Unseal and verify
├── panic-protocol/       # Emergency zeroization
│   └── panic_zeroize.py  # Destroy all credentials
├── demo/                 # Demo video scripts
│   └── demo_script.md    # 60-second demo guide
├── raypher_agent.py      # Unified agent
└── README.md
```

## Demo Video

Watch the 60-second proof of concept: [demo.mp4](demo/demo.mp4)

**Split-screen shows:**

- LEFT: Azure VM successfully unseals identity
- RIGHT: GitHub Codespace fails → Panic protocol fires

## How It Works

1. **Seal Phase**: A secret is sealed to the TPM against PCR 7 (Secure Boot measurement)
2. **Bind Phase**: The sealed object is cryptographically bound to THIS hardware
3. **Verify Phase**: On startup, the agent unseals and proves its identity
4. **Protect Phase**: Any unseal attempt on wrong hardware triggers panic

## Security Properties

| Property | Description |
|----------|-------------|
| **Hardware Binding** | Secret locked to TPM PCR values |
| **Non-Extractable** | Private key never leaves TPM |
| **Tamper Detection** | Boot changes invalidate seal |
| **Self-Destruct** | Panic protocol on mismatch |

## Competitive Positioning

| Feature | RAYPHER | Akeyless | Aembit | Teleport |
|---------|---------|----------|--------|----------|
| Hardware-Bound Identity | ✓ | ✗ | ✗ | ✗ |
| Behavioral Trust Score | ✓ | ✗ | ✓ | ✗ |
| Auto-Zeroization | ✓ | ✗ | ✗ | ✗ |
| Physics-Based Security | ✓ | ✗ | ✗ | ✗ |

## Requirements

- Azure VM with Trusted Launch + vTPM
- Ubuntu 22.04 LTS
- Python 3.8+
- tpm2-tools

## License

Proprietary - All Rights Reserved

---

*"Identity is now bound to atoms, not bits. The Unstealable Bot™ is real."*
