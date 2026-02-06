# RAYPHER MVP Demo Script (60 Seconds)

## Overview

Split-screen demonstration proving hardware-bound AI identity.

- **LEFT SCREEN**: Azure VM with TPM (identity works)
- **RIGHT SCREEN**: GitHub Codespace (identity fails → panic)

---

## Scene 1: Identity Verification (0:00 - 0:20)

### LEFT (Azure VM - TPM Enabled)

```bash
$ python3 raypher_agent.py
============================================================
RAYPHER Agent - The Unstealable Bot
============================================================

[STEP 1] Verifying Hardware Identity...
----------------------------------------
[✓ IDENTITY VERIFIED]
Hardware Token: RAYPHER_SECRET_TOKEN...

[STEP 2] Executing Agent Actions...
----------------------------------------
Action: read_file
  Reading configuration...
  [✓ AUTHORIZED] Trust Score: 100
  → Action 'read_file' completed successfully

[✓ ALL OPERATIONS COMPLETE]
```

### RIGHT (GitHub Codespace - No TPM)

```bash
$ python3 raypher_agent.py
============================================================
RAYPHER Agent - The Unstealable Bot
============================================================

[STEP 1] Verifying Hardware Identity...
----------------------------------------
[✗ HARDWARE MISMATCH]
Error: TPM PCR mismatch

!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
[⚠ INITIATING PANIC PROTOCOL]
!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

[⚠ PANIC PROTOCOL TRIGGERED]
============================================================
Reason: TPM unseal failed - hardware mismatch

[1/3] Clearing TPM...
      [!] tpm2-tools not available (not a TPM system)
[2/3] Destroying sensitive files...
      [✓] Deleted: seal.pub
      [✓] Deleted: seal.priv
      [✓] Deleted: seal.ctx
[3/3] Finalizing zeroization...

[✓ ZEROIZE COMPLETE]
============================================================
```

---

## Scene 2: Behavioral Firewall (0:20 - 0:40)

### LEFT (Azure VM)

```bash
$ python3 spam_attack.py
RAYPHER Spam Attack Simulator
==============================
Sending 20 rapid requests...

Request 1: 200 (approved)
Request 2: 200 (approved)
Request 3: 200 (approved)
Request 4: 200 (approved)
Request 5: 403 (BLOCKED)
Request 6: 403 (BLOCKED)
...

[RESULT] Spam detected and blocked after 4 requests
Trust Score dropped to 0
```

---

## Scene 3: Title Card (0:40 - 0:60)

**Full Screen Display:**

```
╔══════════════════════════════════════════════════════════════╗
║                                                              ║
║                      RAYPHER v1.0                            ║
║                                                              ║
║           Identity Bound to Physics, Not Software            ║
║                                                              ║
║                   The Unstealable Bot™                       ║
║                                                              ║
╚══════════════════════════════════════════════════════════════╝
```

---

## Key Proof Points

1. **✓ Silicon-Bound Identity**: Secret sealed to Azure TPM works ONLY on that hardware
2. **✓ Hardware Mismatch Detection**: Same code fails on GitHub Codespace
3. **✓ Automatic Zeroization**: Panic protocol destroys credentials on theft attempt
4. **✓ Behavioral Firewall**: Spam attacks blocked after 5 requests/second

---

## Recording Checklist

- [ ] OBS Studio installed and configured
- [ ] Split-screen layout ready
- [ ] Azure VM SSH session open (left)
- [ ] GitHub Codespace terminal open (right)
- [ ] Sealed files backed up on Azure
- [ ] Test recording (10 seconds)
- [ ] Final recording (aim for 3 takes max)
