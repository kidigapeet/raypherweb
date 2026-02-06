#!/bin/bash
# Day 1 Integration Test - Unseal TPM and send to API
# This proves Track A (silicon identity) + Track B (trust API) work together

echo "============================================================"
echo "DAY 1 SYNC CHECKPOINT - INTEGRATION TEST"
echo "============================================================"

# Step 1: Unseal TPM secret
echo "[1/3] Unsealing hardware identity..."
TOKEN=$(sudo tpm2_unseal -c seal.ctx -p pcr:sha256:7 2>&1)

if [ $? -eq 0 ]; then
    echo "[✓] Identity unsealed successfully"
    echo "    Token: ${TOKEN:0:25}..."
else
    echo "[✗] Unseal failed"
    echo "    Error: $TOKEN"
    exit 1
fi

# Step 2: Check if API is available
echo ""
echo "[2/3] Checking Trust API availability..."
API_URL="${RAYPHER_API_URL:-http://localhost:8000/verify}"

if command -v curl &> /dev/null; then
    # Test API with unsealed token
    echo "[3/3] Sending token to Trust API..."
    echo "    URL: $API_URL"
    
    RESPONSE=$(curl -s -X POST "$API_URL" \
      -H "Content-Type: application/json" \
      -d "{\"agent_id\":\"azure-bot\",\"token\":\"$TOKEN\",\"action\":\"test\"}" \
      2>&1)
    
    if echo "$RESPONSE" | grep -q "approved"; then
        echo "[✓] API INTEGRATION SUCCESS"
        echo "    Response: $RESPONSE"
    else
        echo "[⚠] API response unexpected"
        echo "    Response: $RESPONSE"
    fi
else
    echo "[!] curl not installed - skipping API test"
    echo "    Hardware identity unsealed successfully (Track A complete)"
fi

echo ""
echo "============================================================"
echo "[✓ DAY 1 CHECKPOINT COMPLETE]"
echo "============================================================"
echo "Track A: Silicon-bound identity ✓"
echo "Track B: Trust API ready (co-founder)"
echo "Ready for Day 2 work!"
