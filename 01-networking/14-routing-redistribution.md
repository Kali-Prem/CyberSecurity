# Routing Redistribution

> **Category:** Networking  
> **Source:** [AFFiNE Note](https://app.affine.pro/workspace/2479709c-d17b-47e1-ae4f-e4a9fd8fe816/5hoHD7ggF9)

---

## Protocol Metrics
- **Static:** None
- **RIP:** Hop Count (`1–15`)
- **OSPF:** Subnets (Cost)
- **EIGRP:** Bandwidth + Delay + Reliability + Load + MTU (e.g., `10000 100 255 1 1500`)

---

## 1. EIGRP ↔ RIP Redistribution
```ios
Router(config)# router eigrp 200
Router(config-router)# network xx.xx.xx.xx
Router(config-router)# redistribute rip metric 10000 100 255 1 1500
Router(config-router)# exit

Router(config)# router rip
Router(config-router)# network xx.xx.xx.xx
Router(config-router)# redistribute eigrp 200 metric 15
Router(config-router)# exit
```

---

## 2. EIGRP ↔ Static Redistribution
```ios
Router(config)# router eigrp 200
Router(config-router)# network xx.xx.xx.xx
Router(config-router)# redistribute static metric 10000 100 255 1 1500
Router(config-router)# exit

Router(config)# ip route xxx.xxx.xxx.xxx xxx.xxx.xxx.xxx xxx.xxx.xxx.xxx
```

### Verification Commands
```ios
Router# show ip route
Router# show ip eigrp neighbors
Router# show ip eigrp topology
```

---

## 3. EIGRP ↔ OSPF Redistribution
```ios
Router(config)# router eigrp 200
Router(config-router)# network xx.xx.xx.xx
Router(config-router)# redistribute ospf 100 metric 10000 100 255 1 1500
Router(config-router)# exit

Router(config)# router ospf 100
Router(config-router)# network x.x.x.x area 0
Router(config-router)# redistribute eigrp 200 metric 2 subnets
Router(config-router)# exit
```

---

## 4. OSPF ↔ Static Redistribution
```ios
Router(config)# router ospf 100
Router(config-router)# network x.x.x.x area 0
Router(config-router)# redistribute static metric 2 subnets
Router(config-router)# exit

Router(config)# ip route xxx.xxx.xxx.xxx xxx.xxx.xxx.xxx xxx.xxx.xxx.xxx
```

---

## 5. OSPF ↔ RIP Redistribution
```ios
Router(config)# router ospf 100
Router(config-router)# network xx.xx.xx.xx area 0
Router(config-router)# redistribute rip metric 2 subnets
Router(config-router)# exit

Router(config)# router rip
Router(config-router)# network xx.xx.xx.xx
Router(config-router)# redistribute ospf 100 metric 15
Router(config-router)# exit
```
