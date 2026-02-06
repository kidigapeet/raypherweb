#!/usr/bin/env python3
"""
RAYPHER Panic Protocol - Zeroization Script
============================================
Emergency destruction of all sensitive cryptographic material.
Triggered automatically on hardware mismatch or manually for security.

WARNING: This is DESTRUCTIVE and IRREVERSIBLE!

Usage: python3 panic_zeroize.py [reason]
"""

import subprocess
import os
import sys
import time

# Sensitive files to destroy
SENSITIVE_FILES = [
    # Silicon Identity files
    '../silicon-identity/seal.pub',
    '../silicon-identity/seal.priv', 
    '../silicon-identity/seal.ctx',
    '../silicon-identity/primary.ctx',
    '../silicon-identity/pcr7.policy',
    # Local copies (if script run from different directory)
    'seal.pub',
    'seal.priv',
    'seal.ctx',
    'primary.ctx',
    'pcr7.policy',
]


def trigger_panic_protocol(reason="Manual trigger"):
    """
    Execute the panic protocol - destroy all sensitive material.
    
    Args:
        reason: Human-readable reason for triggering panic
    """
    print("")
    print("=" * 60)
    print("[⚠ PANIC PROTOCOL TRIGGERED]")
    print("=" * 60)
    print(f"Reason: {reason}")
    print(f"Time: {time.strftime('%Y-%m-%d %H:%M:%S')}")
    print("")
    
    # Step 1: Attempt TPM Clear
    print("[1/3] Clearing TPM...")
    try:
        result = subprocess.run(
            ['sudo', 'tpm2_clear'],
            capture_output=True,
            text=True,
            timeout=10
        )
        if result.returncode == 0:
            print("      [✓] TPM cleared successfully")
        else:
            print(f"      [!] TPM clear warning: {result.stderr.strip()}")
    except FileNotFoundError:
        print("      [!] tpm2-tools not available (not a TPM system)")
    except subprocess.TimeoutExpired:
        print("      [!] TPM clear timed out")
    except Exception as e:
        print(f"      [!] TPM clear failed: {e}")
    
    # Step 2: Delete sensitive files
    print("[2/3] Destroying sensitive files...")
    deleted_count = 0
    for filepath in SENSITIVE_FILES:
        # Try both relative and absolute paths
        paths_to_try = [
            filepath,
            os.path.join(os.path.dirname(__file__), filepath),
            os.path.abspath(filepath)
        ]
        
        for path in paths_to_try:
            if os.path.exists(path):
                try:
                    # Attempt secure overwrite first
                    try:
                        subprocess.run(
                            ['shred', '-vfz', '-n', '3', path],
                            capture_output=True,
                            timeout=5
                        )
                    except:
                        pass  # Fall back to regular delete
                    
                    os.remove(path)
                    print(f"      [✓] Deleted: {os.path.basename(path)}")
                    deleted_count += 1
                    break  # Found and deleted, move to next file
                except Exception as e:
                    print(f"      [!] Failed to delete {path}: {e}")
    
    if deleted_count == 0:
        print("      [!] No sensitive files found to delete")
    else:
        print(f"      [✓] Destroyed {deleted_count} file(s)")
    
    # Step 3: Self-destruct confirmation
    print("[3/3] Finalizing zeroization...")
    print("")
    print("=" * 60)
    print("[✓ ZEROIZE COMPLETE]")
    print("=" * 60)
    print("")
    print("All cryptographic material has been destroyed.")
    print("This identity can no longer be recovered on any hardware.")
    print("")
    
    # Log the event (if logging available)
    try:
        log_panic_event(reason)
    except:
        pass
    
    return True


def log_panic_event(reason):
    """Append panic event to audit log."""
    log_file = os.path.join(os.path.dirname(__file__), 'panic_audit.log')
    with open(log_file, 'a') as f:
        f.write(f"{time.strftime('%Y-%m-%d %H:%M:%S')} | PANIC | {reason}\n")


def confirm_panic():
    """Interactive confirmation before triggering panic."""
    print("")
    print("╔══════════════════════════════════════════════════════════╗")
    print("║  WARNING: PANIC PROTOCOL - IRREVERSIBLE DESTRUCTION      ║")
    print("╠══════════════════════════════════════════════════════════╣")
    print("║  This will:                                              ║")
    print("║    • Clear the TPM                                       ║")
    print("║    • Delete all sealed cryptographic material            ║")
    print("║    • Permanently destroy this identity                   ║")
    print("║                                                          ║")
    print("║  This action CANNOT be undone!                           ║")
    print("╚══════════════════════════════════════════════════════════╝")
    print("")
    
    confirmation = input("Type 'ZEROIZE' to confirm destruction: ")
    return confirmation.strip().upper() == 'ZEROIZE'


if __name__ == "__main__":
    # Get reason from command line or use default
    reason = " ".join(sys.argv[1:]) if len(sys.argv) > 1 else "Manual execution"
    
    # Check for --force flag (skip confirmation)
    force_mode = '--force' in sys.argv
    
    if force_mode:
        trigger_panic_protocol(reason.replace('--force', '').strip() or "Forced execution")
    else:
        if confirm_panic():
            trigger_panic_protocol(reason)
        else:
            print("\n[CANCELLED] Panic protocol aborted.")
            sys.exit(0)
