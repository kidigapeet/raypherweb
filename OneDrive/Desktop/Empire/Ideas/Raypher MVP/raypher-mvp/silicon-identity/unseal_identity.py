#!/usr/bin/env python3
"""
RAYPHER Silicon Identity - TPM Unseal Script
=============================================
Unseals a secret from the TPM that was previously sealed against PCR 7.
This proves the identity is bound to specific hardware - if the hardware
changes, the unseal will fail.

Usage: python3 unseal_identity.py
Requires: tpm2-tools installed, sealed files present
"""

import subprocess
import sys
import os

# Path to sealed context file
SEAL_CTX = "seal.ctx"

def unseal_tpm_secret():
    """
    Attempt to unseal the TPM-protected secret.
    
    Returns:
        str: The unsealed secret on success
        
    Raises:
        SystemExit: On hardware mismatch or TPM failure
    """
    # Check if sealed files exist
    if not os.path.exists(SEAL_CTX):
        print("[✗ SEALED FILES NOT FOUND]")
        print("Error: seal.ctx not found. Run seal_secret.sh first.")
        sys.exit(1)
    
    try:
        print("[...] Attempting TPM unseal...")
        result = subprocess.run(
            ['sudo', 'tpm2_unseal', '-c', SEAL_CTX, '-p', 'pcr:sha256:7'],
            capture_output=True,
            text=True,
            timeout=10
        )
        
        if result.returncode == 0:
            secret = result.stdout.strip()
            print("[✓ IDENTITY VERIFIED]")
            print(f"Hardware Token: {secret}")
            return secret
        else:
            print("[✗ HARDWARE MISMATCH]")
            print(f"Error: {result.stderr.strip()}")
            
            # Trigger panic protocol on hardware mismatch
            trigger_panic_on_mismatch()
            sys.exit(1)
            
    except subprocess.TimeoutExpired:
        print("[✗ TPM TIMEOUT]")
        print("Error: TPM operation timed out after 10 seconds")
        sys.exit(1)
        
    except FileNotFoundError:
        print("[✗ TPM TOOLS NOT FOUND]")
        print("Error: tpm2-tools not installed. Run: sudo apt install tpm2-tools")
        sys.exit(1)
        
    except Exception as e:
        print(f"[✗ TPM FAILURE] {e}")
        trigger_panic_on_mismatch()
        sys.exit(1)


def trigger_panic_on_mismatch():
    """Import and trigger panic protocol on hardware mismatch."""
    try:
        # Try to import panic module from parent or sibling directory
        sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'panic-protocol'))
        import panic_zeroize
        panic_zeroize.trigger_panic_protocol("Hardware mismatch detected")
    except ImportError:
        print("[⚠ PANIC MODULE NOT FOUND]")
        print("Warning: Could not import panic_zeroize module")
        print("Manual cleanup required: delete seal.* files")


def check_tpm_available():
    """Check if TPM device is available on this system."""
    tpm_devices = ['/dev/tpmrm0', '/dev/tpm0']
    
    for device in tpm_devices:
        if os.path.exists(device):
            print(f"[✓] TPM device found: {device}")
            return True
    
    print("[✗] No TPM device found")
    print("This system does not have TPM hardware.")
    print("Expected devices: /dev/tpmrm0 or /dev/tpm0")
    return False


if __name__ == "__main__":
    print("=" * 60)
    print("RAYPHER Silicon Identity Verification")
    print("=" * 60)
    
    # Optional: Check TPM availability first
    if len(sys.argv) > 1 and sys.argv[1] == "--check":
        available = check_tpm_available()
        sys.exit(0 if available else 1)
    
    # Attempt to unseal the secret
    secret = unseal_tpm_secret()
    
    if secret:
        print("\n[SUCCESS] Identity bound to this hardware")
        print("This secret cannot be extracted on any other machine.")
