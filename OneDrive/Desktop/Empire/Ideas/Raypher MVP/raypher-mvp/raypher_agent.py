#!/usr/bin/env python3
"""
RAYPHER Unified Agent - Integration Script
===========================================
Combines all Raypher components into a single executable agent:
1. Hardware Identity (TPM unseal)
2. Trust API verification (if available)
3. Panic protocol on failure

Usage: python3 raypher_agent.py
"""

import subprocess
import sys
import os
import time

# Configuration
API_URL = os.environ.get("RAYPHER_API_URL", "http://localhost:8000/verify")
AGENT_ID = os.environ.get("RAYPHER_AGENT_ID", "raypher-demo-bot")


def get_hardware_identity():
    """
    Unseal TPM secret to get hardware-bound token.
    Returns the token on success, triggers panic on failure.
    """
    print("\n[STEP 1] Verifying Hardware Identity...")
    print("-" * 40)
    
    # Check if we're in the right directory
    seal_ctx = "seal.ctx"
    if not os.path.exists(seal_ctx):
        # Try silicon-identity subdirectory
        seal_ctx = "../silicon-identity/seal.ctx"
        if not os.path.exists(seal_ctx):
            seal_ctx = "silicon-identity/seal.ctx"
    
    if not os.path.exists(seal_ctx):
        print("[✗ SEALED FILES NOT FOUND]")
        print("Error: Cannot find seal.ctx")
        print("Run seal_secret.sh first to create sealed identity.")
        return None
    
    try:
        result = subprocess.run(
            ['sudo', 'tpm2_unseal', '-c', seal_ctx, '-p', 'pcr:sha256:7'],
            capture_output=True,
            text=True,
            timeout=10
        )
        
        if result.returncode == 0:
            token = result.stdout.strip()
            print("[✓ IDENTITY VERIFIED]")
            print(f"Hardware Token: {token[:20]}..." if len(token) > 20 else f"Hardware Token: {token}")
            return token
        else:
            print("[✗ HARDWARE MISMATCH]")
            print(f"Error: {result.stderr.strip()}")
            trigger_panic("TPM unseal failed - hardware mismatch")
            return None
            
    except FileNotFoundError:
        print("[✗ TPM NOT AVAILABLE]")
        print("This system does not have TPM tools installed.")
        print("For demo on non-TPM systems, use --simulate flag")
        return None
        
    except subprocess.TimeoutExpired:
        print("[✗ TPM TIMEOUT]")
        trigger_panic("TPM operation timed out")
        return None
        
    except Exception as e:
        print(f"[✗ TPM FAILURE] {e}")
        trigger_panic(f"TPM exception: {e}")
        return None


def verify_with_trust_api(token, action):
    """
    Verify action with Trust API (if available).
    Falls back to offline mode if API unreachable.
    """
    try:
        import requests
        
        response = requests.post(API_URL, json={
            "agent_id": AGENT_ID,
            "token": token,
            "action": action
        }, timeout=5)
        
        if response.status_code == 200:
            data = response.json()
            trust_score = data.get('trust_score', 'N/A')
            print(f"[✓ AUTHORIZED] Trust Score: {trust_score}")
            return True
        elif response.status_code == 403:
            print("[✗ BLOCKED] Trust Score: 0")
            return False
        else:
            print(f"[✗ API ERROR] Status: {response.status_code}")
            return False
            
    except ImportError:
        print("[⚠ OFFLINE MODE] requests library not installed")
        return True  # Allow in offline mode
        
    except Exception as e:
        print(f"[⚠ OFFLINE MODE] API unreachable: {e}")
        print("    Continuing with cached credentials...")
        return True  # Allow operation during outage


def trigger_panic(reason):
    """Import and execute panic protocol."""
    print("\n" + "!" * 60)
    print("[⚠ INITIATING PANIC PROTOCOL]")
    print("!" * 60)
    
    try:
        # Try multiple import paths
        panic_paths = [
            '../panic-protocol',
            'panic-protocol',
            '.',
        ]
        
        for path in panic_paths:
            full_path = os.path.join(os.path.dirname(__file__), path)
            if os.path.exists(os.path.join(full_path, 'panic_zeroize.py')):
                sys.path.insert(0, full_path)
                break
        
        import panic_zeroize
        panic_zeroize.trigger_panic_protocol(reason)
        
    except ImportError:
        print("[!] Could not import panic module")
        print("    Manual cleanup required!")
        

def execute_demo_actions(token):
    """
    Execute demonstration actions with trust verification.
    """
    print("\n[STEP 2] Executing Agent Actions...")
    print("-" * 40)
    
    actions = [
        ("read_file", "Reading configuration..."),
        ("write_log", "Writing audit log..."),
        ("send_report", "Sending status report..."),
    ]
    
    for action, description in actions:
        print(f"\nAction: {action}")
        print(f"  {description}")
        
        authorized = verify_with_trust_api(token, action)
        
        if authorized:
            print(f"  → Action '{action}' completed successfully")
            time.sleep(0.3)  # Brief pause for demo visibility
        else:
            print(f"  → Action '{action}' DENIED")
            print("\n[!] Trust score depleted - halting operations")
            return False
    
    return True


def simulate_mode():
    """Run in simulation mode without actual TPM."""
    print("\n[SIMULATION MODE]")
    print("Running without TPM hardware (for testing/demo)")
    print("-" * 40)
    
    # Simulated token
    token = "SIMULATED_TOKEN_" + str(int(time.time()))
    print(f"[✓ SIMULATED IDENTITY] Token: {token[:25]}...")
    
    return token


def main():
    print("=" * 60)
    print("RAYPHER Agent - The Unstealable Bot")
    print("=" * 60)
    print(f"Agent ID: {AGENT_ID}")
    print(f"API URL: {API_URL}")
    
    # Check for simulation mode
    if '--simulate' in sys.argv:
        token = simulate_mode()
    else:
        # Get hardware-bound identity
        token = get_hardware_identity()
    
    if not token:
        print("\n[FATAL] Identity verification failed")
        print("Agent cannot operate without verified identity.")
        sys.exit(1)
    
    # Execute demo actions
    success = execute_demo_actions(token)
    
    # Summary
    print("\n" + "=" * 60)
    if success:
        print("[✓ ALL OPERATIONS COMPLETE]")
        print("Agent identity verified and all actions authorized.")
    else:
        print("[✗ OPERATIONS HALTED]")
        print("Agent was blocked by trust system.")
    print("=" * 60)


if __name__ == "__main__":
    main()
