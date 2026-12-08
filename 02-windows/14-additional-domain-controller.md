# Additional Domain Controller (ADC)

> **Category:** Windows  
> **Source:** [AFFiNE Note](https://app.affine.pro/workspace/2479709c-d17b-47e1-ae4f-e4a9fd8fe816/NLS7ol8Tp7)

---

## What is an ADC?
An **Additional Domain Controller (ADC)** is a secondary Domain Controller in an Active Directory domain that provides:
- **Redundancy & High Availability** (failover if PDC goes down)
- **Load Balancing** for authentication requests across sites
- **Multi-master Replication** of `NTDS.dit` and `SYSVOL`
- **FSMO Role Takeover** capability if the primary DC fails

### Primary DC (PDC) vs Additional DC (ADC)

| Aspect | Primary DC (PDC) | Additional DC (ADC) |
| :--- | :--- | :--- |
| **FSMO Roles** | Holds roles initially | Can seize/take over roles |
| **Replication** | Origin of initial domain | Receives and replicates changes |
| **Failure Impact** | Critical if no ADC exists | Minimal if PDC is offline |
| **Setup Requirement** | First DC in the domain | Requires an existing DC |

---

## Step-by-Step ADC Setup

### Prerequisites
- Primary DC operational, with proper DNS connectivity.
- Static IP configured on the new server, pointing **Preferred DNS** to the existing DC.
- Unique hostname set and server **joined to the existing domain**.

### Installation & Promotion
1. **Install AD DS Role:** `Server Manager → Add Roles and Features → Active Directory Domain Services → Install`.
2. **Promote to Domain Controller:**
   - **Deployment Configuration:** Select **Add a domain controller to an existing domain** → enter domain name and Domain Admin credentials.
   - **Domain Controller Options:** Check **DNS Server** and **Global Catalog**; set **DSRM password**.
   - **Additional Options:** Choose **Replicate from** existing DC (or use **IFM**).
   - **Paths & Prerequisites Check:** Confirm defaults → **Install** (reboots automatically).

---

## Verification Commands

```cmd
:: List all Domain Controllers in the domain
netdom query dc

:: Check replication summary and status
repadmin /replsummary
repadmin /showrepl
```

- Also verify in **Active Directory Sites and Services**, **DNS Manager**, and confirm `\\ADC-Server-Name\SYSVOL` and `\\ADC-Server-Name\NETLOGON` shares are accessible.
