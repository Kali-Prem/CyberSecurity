# Routing Protocols

> **Category:** Networking  
> **Source:** [AFFiNE Note](https://app.affine.pro/workspace/2479709c-d17b-47e1-ae4f-e4a9fd8fe816/7OAIa2yt0C)

---

## IP Routing
**IP Routing** is the process of sending data from one IP network to another network (used in **WANs** to connect multiple LANs).
- Routers maintain a **routing table** and select paths based on the **longest prefix match** for the destination IP.

### Types of IP Routing
1. **Static Routing**
2. **Dynamic Routing** ([Sub-page](https://app.affine.pro/workspace/2479709c-d17b-47e1-ae4f-e4a9fd8fe816/-Fhzo2uUvK?refreshKey=d_I0BtuWjEo93CCxHEKQ2))
3. **Default Routing** ([Sub-page](https://app.affine.pro/workspace/2479709c-d17b-47e1-ae4f-e4a9fd8fe816/oViLeLzuQq?refreshKey=fuH-oEXO5-AmkNmBmzjug))

---

## Static Routing
- Manually configured by the network administrator; ideal for small networks.
- Reliable and secure with zero protocol overhead (low CPU/bandwidth usage), but not scalable for large networks.

### Syntax
```ios
Router(config)# ip route <Destination_Network> <Subnet_Mask> <Next_Hop_IP>
```
- `Destination_Network`: IP network to reach.
- `Subnet_Mask`: Mask of the destination network.
- `Next_Hop_IP`: IP of the next router towards the destination.

### Example Multi-Router Static Configuration

#### Bhopal Router
```ios
ip route 192.168.2.0 255.255.255.0 11.0.0.2
ip route 192.168.3.0 255.255.255.0 11.0.0.2
ip route 192.168.4.0 255.255.255.0 11.0.0.2
ip route 12.0.0.0 255.0.0.0 11.0.0.2
ip route 13.0.0.0 255.0.0.0 11.0.0.2
```

#### Mumbai Router
```ios
ip route 192.168.1.0 255.255.255.0 11.0.0.1
ip route 192.168.3.0 255.255.255.0 12.0.0.2
ip route 192.168.4.0 255.255.255.0 12.0.0.2
ip route 13.0.0.0 255.0.0.0 12.0.0.2
```

#### Indore Router
```ios
ip route 192.168.1.0 255.255.255.0 12.0.0.1
ip route 192.168.2.0 255.255.255.0 12.0.0.1
ip route 192.168.4.0 255.255.255.0 13.0.0.2
ip route 11.0.0.0 255.0.0.0 12.0.0.1
```

#### Delhi Router
```ios
ip route 192.168.2.0 255.255.255.0 13.0.0.1
ip route 192.168.3.0 255.255.255.0 13.0.0.1
ip route 192.168.4.0 255.255.255.0 13.0.0.1
ip route 11.0.0.0 255.0.0.0 13.0.0.1
ip route 12.0.0.0 255.0.0.0 13.0.0.1
```
