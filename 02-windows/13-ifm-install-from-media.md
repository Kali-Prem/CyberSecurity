# Install From Media (IFM)

> **Category:** Windows  
> **Source:** [AFFiNE Note](https://app.affine.pro/workspace/2479709c-d17b-47e1-ae4f-e4a9fd8fe816/LVfKimZHCH)

---

## What is IFM?
**Install From Media (IFM)** allows promoting a new Domain Controller (DC) using a **local copy** of Active Directory data instead of replicating the entire database over the WAN—ideal for branch offices or slow links.

### What IFM Includes
- `NTDS.dit` (Active Directory database)
- `SYSVOL` (Group Policies and scripts — optional)
- Registry information for AD DS setup

### Media Types (`ntdsutil`)
1. **Full DC** install media
2. **RODC (Read-Only Domain Controller)** install media

---

## Creating IFM Media on an Existing DC

Open **Command Prompt (as Administrator)** and run:
```cmd
ntdsutil
ntdsutil: activate instance ntds
ntdsutil: ifm
ifm: create full C:\IFM
```

---

## Using IFM During ADC Promotion
1. Copy `C:\IFM` to the new server.
2. In **Server Manager → AD DS Configuration Wizard**, check **Install from media** and browse to the `C:\IFM` folder.
3. Complete promotion as usual—only delta changes since media creation will replicate over the network.

---

## Key Notes
- IFM media must be created from a DC running the **same or newer** Windows Server version as the target ADC.
- Use recent media to minimize post-promotion replication traffic.
