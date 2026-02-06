# Azure VM Setup Guide - Trusted Launch with TPM

## Quick Setup via Azure Portal

### Step 1: Login to Azure Portal

Open <https://portal.azure.com> and sign in with your Azure account.

### Step 2: Create Virtual Machine

1. Click **"Create a resource"** (+ icon in top left)
2. Search for **"Virtual Machine"** and click Create

### Step 3: Basic Settings

| Setting | Value |
|---------|-------|
| **Subscription** | Your subscription |
| **Resource group** | Create new: `raypher-mvp-rg` |
| **VM name** | `raypher-tpm-vm` |
| **Region** | (US) East US (or nearest) |
| **Image** | Ubuntu Server 22.04 LTS - x64 Gen2 |
| **Size** | Standard_B1s (cheapest, ~$7/month) |

### Step 4: ⚠️ CRITICAL - Security Type (Enable TPM)

1. Scroll to **Security type**
2. Select: **"Trusted launch virtual machines"**
3. Check: ✅ **Enable secure boot**
4. Check: ✅ **Enable vTPM**

> Without these settings, TPM will NOT be available!

### Step 5: Administrator Account

| Setting | Value |
|---------|-------|
| **Authentication type** | SSH public key |
| **Username** | `azureuser` |
| **SSH key source** | Generate new key pair |
| **Key pair name** | `raypher-key` |

### Step 6: Inbound Ports

- Check: ✅ **SSH (22)**

### Step 7: Review + Create

1. Click **"Review + create"**
2. Review settings (ensure "Trusted launch" is shown)
3. Click **"Create"**
4. **Download the SSH private key** when prompted!

---

## After VM is Created

### Connect via SSH

```powershell
# Windows PowerShell
ssh -i "C:\Users\rayki\Downloads\raypher-tpm-vm_key.pem" azureuser@<VM_PUBLIC_IP>

# Example with your current VM IP:
# ssh -i "C:\Users\rayki\Downloads\raypher-tpm-vm_key.pem" azureuser@68.221.172.176
```

### Verify TPM is Available

```bash
# Check TPM device exists
ls /dev/tpmrm0
# Should show: /dev/tpmrm0

# Install TPM tools
sudo apt-get update
sudo apt-get install -y tpm2-tools git python3 python3-pip

# Test TPM
sudo tpm2_getrandom 16
# Should show 16 bytes of hex = TPM is working!
```

### Clone and Run Raypher

```bash
# Clone your repo (or copy files)
git clone https://github.com/YOUR_USER/raypher-mvp.git
cd raypher-mvp/silicon-identity

# Seal secret to TPM
chmod +x seal_secret.sh
./seal_secret.sh "MY_SECRET_TOKEN_123"

# Verify it works
python3 unseal_identity.py
# Expected: [✓ IDENTITY VERIFIED]
```

---

## Cost Estimate

- **Standard_B1s**: ~$7-10/month
- **Or use Free Tier** if available on your account

## Troubleshooting

### "TPM device not found"

- Ensure you selected **"Trusted launch virtual machines"**
- Verify vTPM checkbox was enabled
- May need to recreate VM with correct settings

### SSH connection refused

- Check NSG allows port 22
- Verify VM is running (not stopped)
