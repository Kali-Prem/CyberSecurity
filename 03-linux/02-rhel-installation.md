# Red Hat Enterprise Linux (RHEL) Installation

> **Category:** Linux  
> **Source:** [AFFiNE Note](https://app.affine.pro/workspace/2479709c-d17b-47e1-ae4f-e4a9fd8fe816/hz_jIjPGDh?mode=page)

---

## Prerequisites
- **RHEL ISO** (from Red Hat official site)
- **Minimum Hardware:** 2 GB RAM (4 GB recommended), 20 GB Disk Space, 1 GHz CPU

---

## Installation Steps (VM / VirtualBox)

1. **Create Virtual Machine:**
   - Select **Typical** → **Installer Disc Image File (ISO)** → choose RHEL ISO.
   - Guest OS: **Linux → Red Hat Enterprise Linux 64-bit**.
   - Allocate **20 GB** disk capacity → **Finish**.
2. **Boot & Start Installer:**
   - Select **Install Red Hat Enterprise Linux** → choose Language → **Continue**.
3. **Configure Installation Settings:**
   - **Installation Destination (Disk Partitioning):** Automatic or Manual (**Custom → Standard Partition**):
     - `/boot` — `4G`
     - `swap` — `2 × RAM` size
     - `/` — remaining disk space
   - **Software Selection:** *Server with GUI* + *Development Tools*.
   - **Users & Security:** Set **Root Password** and create a **Standard User**.
4. **Begin Installation & Reboot:**
   - Click **Begin Installation**, wait for completion, and **Reboot**.
