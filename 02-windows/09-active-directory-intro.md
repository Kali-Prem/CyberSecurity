# Introduction to Active Directory (ADDS)

> **Category:** Windows  
> **Source:** [AFFiNE Note](https://app.affine.pro/workspace/2479709c-d17b-47e1-ae4f-e4a9fd8fe816/LI6OZR-q1F)

---

## What is Active Directory?
**Active Directory (AD)** is Microsoft's directory service for Windows Server. It centralizes **authentication**, **authorization**, and resource management across a network.

### Key Components of ADDS

| Component | Description |
| :--- | :--- |
| **Domain Controller (DC)** | Server storing ADDS database; manages users, groups, computers, and authentication |
| **Domain** | Logical group of computers/users sharing a centralized directory database |
| **Domain Tree** | Collection of domains sharing a common namespace (domain + subdomains) |
| **Forest** | Collection of multiple domain trees in an AD network |
| **Organizational Unit (OU)** | Container within a domain to organize users, groups, computers, and apply GPOs |
| **Global Catalog** | Distributed data repository supporting searches across domains in a forest |

---

## Workgroup vs Domain

| Workgroup | Domain |
| :--- | :--- |
| Administered individually on each PC | Centralized administration via Domain Controller |
| Local user accounts stored in local **SAM** database | Domain accounts stored in centralized **AD** database |
| Best for small peer-to-peer networks | Best for enterprise/multi-machine networks |

---

## ADDS Database & Admin Console
- **Database File:** `ntds.dit` (New Technology Directory Services – Directory Information Tree)
- **Location:** `C:\Windows\NTDS\`
- **Admin Console:** **Active Directory Users and Computers (ADUC)** → run `dsa.msc`
