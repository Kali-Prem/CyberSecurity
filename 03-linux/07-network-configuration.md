# Linux Network Configuration

> **Category:** Linux  
> **Source:** [AFFiNE Note](https://app.affine.pro/workspace/2479709c-d17b-47e1-ae4f-e4a9fd8fe816/fmHsECU95P)

---

## 1. Check Network Interfaces

```bash
ip a                        # Show IP addresses and interfaces
ifconfig                    # Legacy interface info
ifconfig <NICName>          # Specific interface details
nmcli device status         # NetworkManager device status
```

---

## 2. Configure Network via TUI (`nmtui`)
1. Run `nmtui` → **Edit a connection**.
2. Select interface (e.g., `eth0`, `ens33`).
3. Choose **Manual** (Static IP, Gateway, DNS) or **Automatic (DHCP)**.
4. Save and exit.

---

## 3. Configure Network via CLI (`nmcli`)

```bash
# Modify existing connection from DHCP to Static IP
nmcli con modify ens160 ipv4.addresses 192.168.92.132/24 ipv4.gateway 192.168.92.1 ipv4.dns 8.8.8.8 ipv4.method manual

# Add a new static Ethernet connection
nmcli con add type ethernet ifname eth0 con-name my-static-conn ipv4.addresses 192.168.1.100/24 gw4 192.168.1.1 ipv4.dns 8.8.8.8 ipv4.method manual

# Switch back to DHCP
nmcli con mod ens160 ipv4.method auto

# Bring connection up / down
nmcli con up ens160
nmcli con down ens160
```

---

## 4. Verify Connectivity

```bash
nmcli con show              # List connections
nmcli con show ens160       # Connection details
ping -c 4 8.8.8.8           # Test internet connectivity
```

### Troubleshooting VMware Bridge/NAT Network
Shut down VM → **VMware Workstation → Edit → Virtual Network Editor → Change Settings → Restore Default Settings** → restart VM.
