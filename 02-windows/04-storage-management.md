# Storage & Disk Management

> **Category:** Windows  
> **Source:** [AFFiNE Note](https://app.affine.pro/workspace/2479709c-d17b-47e1-ae4f-e4a9fd8fe816/zwu9e33afS)

---

## Disk Management (`diskmgmt.msc`)
Built-in Windows tool to create/format partitions, assign drive letters, shrink/expand volumes, and convert between **Basic** and **Dynamic** disks.

### Disk Types
1. **Basic Disk:** Traditional storage supporting Primary, Extended, and Logical partitions. Cannot span multiple disks; no built-in fault tolerance.
2. **Dynamic Disk:** Supports spanning multiple disks, redundancy, and performance volumes (Simple, Spanned, Striped, Mirrored, RAID-5).

---

## Dynamic Volume Types

| Volume Type | Fault Tolerance | Performance | Disks Required | Best Use Case |
| :--- | :---: | :--- | :---: | :--- |
| **Simple Volume** | ❌ | Normal | `1` | Basic single-disk storage |
| **Spanned Volume** | ❌ | Normal | `2+` | Combine free space across disks (1 disk failure = total loss) |
| **Striped (RAID-0)** | ❌ | High | `2+` | High-speed I/O (1 disk failure = total loss) |
| **Mirrored (RAID-1)** | ✅ | Normal | `2` | Redundancy for critical data (50% usable capacity) |
| **RAID-5 Volume** | ✅ | Moderate | `3+` | Balanced redundancy + performance (survives 1 disk failure; e.g., 3×10 GB = 66.6% data, 33.3% parity) |

---

## Partition Styles

1. **MBR (Master Boot Record):** Legacy standard. Max **2 TB** disk size, up to **4 primary partitions** (or 3 primary + 1 extended).
2. **GPT (GUID Partition Table):** Modern standard. Supports disks **> 2 TB**, up to **128 partitions**, and redundant partition tables.

---

## File Systems

| File System | Max File / Volume | Key Features | Best Use Case |
| :--- | :--- | :--- | :--- |
| **NTFS** | Up to 16 TB+ | Default for Windows; permissions, EFS encryption, compression, quotas, journaling | Modern Windows OS & servers |
| **ReFS** | Very large | Introduced in Server 2012; data integrity & auto-repair; no boot/encryption/compression | High-reliability enterprise storage |
| **FAT32** | 4 GB file / 8 TB vol | Legacy, cross-platform (Windows/Linux/macOS); no security/compression | Small USB drives & legacy devices |
| **exFAT** | > 4 GB files | Modern FAT32 replacement; cross-platform | External drives & flash storage |
