#!/bin/bash
# ============================================================================
# RAYPHER Silicon Identity - TPM Seal Script
# ============================================================================
# Seals a secret to the TPM against PCR 7 (Secure Boot measurement).
# The secret can ONLY be unsealed on this exact hardware configuration.
#
# Prerequisites:
#   - Azure VM with Trusted Launch (vTPM enabled)
#   - Ubuntu 22.04 LTS
#   - tpm2-tools installed
#
# Usage: ./seal_secret.sh [SECRET_VALUE]
# ============================================================================

set -e  # Exit on any error

# Configuration
SECRET_VALUE="${1:-RAYPHER_SECRET_TOKEN_$(date +%s)}"
SECRET_FILE="secret.key"
PCR_POLICY="pcr7.policy"
PRIMARY_CTX="primary.ctx"
SEAL_PUB="seal.pub"
SEAL_PRIV="seal.priv"
SEAL_CTX="seal.ctx"

echo "============================================================"
echo "RAYPHER TPM Secret Sealing"
echo "============================================================"

# Step 0: Check TPM availability
echo "[1/6] Checking TPM availability..."
if [ ! -e /dev/tpmrm0 ]; then
    echo "[✗] TPM device /dev/tpmrm0 not found!"
    echo "    This script requires a TPM 2.0 device."
    echo "    On Azure, ensure 'Trusted Launch' is enabled with vTPM."
    exit 1
fi
echo "[✓] TPM device found: /dev/tpmrm0"

# Step 1: Verify tpm2-tools is installed
echo "[2/6] Verifying tpm2-tools installation..."
if ! command -v tpm2_getrandom &> /dev/null; then
    echo "[!] tpm2-tools not found. Installing..."
    sudo apt-get update
    sudo apt-get install -y tpm2-tools
fi
echo "[✓] tpm2-tools available"

# Step 2: Test TPM communication
echo "[3/6] Testing TPM communication..."
RANDOM_HEX=$(sudo tpm2_getrandom 8 --hex)
if [ -z "$RANDOM_HEX" ]; then
    echo "[✗] Failed to communicate with TPM"
    exit 1
fi
echo "[✓] TPM responsive (random: $RANDOM_HEX)"

# Step 3: Create the secret file
echo "[4/6] Creating secret to seal..."
echo -n "$SECRET_VALUE" > "$SECRET_FILE"
echo "[✓] Secret created: ${SECRET_VALUE:0:20}..."

# Step 4: Create PCR policy and seal
echo "[5/6] Sealing secret to TPM PCR 7..."

# Create policy based on PCR 7 (Secure Boot measurement)
sudo tpm2_createpolicy --policy-pcr -l sha256:7 -f "$PCR_POLICY"
echo "    [✓] PCR policy created"

# Create primary key in owner hierarchy
sudo tpm2_createprimary -C o -g sha256 -G rsa -c "$PRIMARY_CTX"
echo "    [✓] Primary key created"

# Create sealed object with PCR policy
sudo tpm2_create -C "$PRIMARY_CTX" -g sha256 \
    -u "$SEAL_PUB" -r "$SEAL_PRIV" \
    -L "$PCR_POLICY" -i "$SECRET_FILE"
echo "    [✓] Sealed object created"

# Load the sealed object
sudo tpm2_load -C "$PRIMARY_CTX" -u "$SEAL_PUB" -r "$SEAL_PRIV" -c "$SEAL_CTX"
echo "    [✓] Sealed object loaded"

# Step 5: Secure deletion of plaintext secret
echo "[6/6] Securely deleting plaintext secret..."
shred -vfz -n 3 "$SECRET_FILE" 2>/dev/null || rm -f "$SECRET_FILE"
echo "[✓] Plaintext secret destroyed"

# Summary
echo ""
echo "============================================================"
echo "[✓ SEAL COMPLETE]"
echo "============================================================"
echo "Sealed files created:"
ls -lh "$SEAL_PUB" "$SEAL_PRIV" "$SEAL_CTX" "$PCR_POLICY" "$PRIMARY_CTX"
echo ""
echo "To unseal (on THIS machine only):"
echo "  python3 unseal_identity.py"
echo ""
echo "WARNING: These files are hardware-bound!"
echo "         They will NOT work on any other machine."
echo "============================================================"

# Create backup reminder
echo ""
echo "[!] BACKUP RECOMMENDATION:"
echo "    cp seal.pub seal.pub.backup"
echo "    cp seal.priv seal.priv.backup"
echo "    cp seal.ctx seal.ctx.backup"
