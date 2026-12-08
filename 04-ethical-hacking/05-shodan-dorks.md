# Shodan Dorking Cheatsheet

> **Category:** Ethical Hacking  
> **Source:** [AFFiNE Note](https://app.affine.pro/workspace/2479709c-d17b-47e1-ae4f-e4a9fd8fe816/6pKB31070FbOOVxdsPajM?mode=page)

---

## Databases
```text
"MongoDB Server Information" port:27017 -authentication
"Set-Cookie: mongo-express=" "200 OK"
mysql port:"3306"
port:"9200" all:"elastic indices"
port:5432 PostgreSQL
```

## Exposed Services & Ports
```text
proftpd port:21
"220" "230 Login successful." port:21
openssh port:22
port:"23"
port:"25" product:"exim"
port:"11211" product:"Memcached"
"X-Jenkins" "Set-Cookie: JSESSIONID" http.title:"Dashboard"
"port: 53" Recursion: Enabled
```

## Web Servers & Infrastructure
```text
product:"Apache httpd" port:"80"
product:"Microsoft IIS httpd"
product:"nginx"
"port: 8080" product:"nginx"
port:8291 os:"MikroTik RouterOS 6.45.9"
```

## OS, Location & SSL Filters
```text
os:"windows 7"
os:"Windows 10 Home 19041"
os:"Linux"
country:"UK"
"city: London"
geo:"51.5074, 0.1278"
os:"windows 7" country:"UK"
ssl.cert.issuer.cn:example.com ssl.cert.subject.cn:example.com
ssl.cert.expired:true
```

## IoT, Remote Desktop, NAS & Printers
- **Webcams:** `Server: SQ-WEBCAM` · `"Server: yawcam" "Mime-Type: text/html"`
- **ICS / SCADA:** `title:"xzeres wind"` · `port:5006,5007 product:mitsubishi` · `"Server: gSOAP/2.8" "Content-Length: 583"`
- **Remote Desktop:** `remote desktop "port:3389"` · `"authentication disabled" "RFB 003.008"` (VNC)
- **NAS / Media:** `"Authentication: disabled" port:445` · `"X-Plex-Protocol" "200 OK" port:32400`
- **Printers:** `"Serial Number:" "Built:" "Server: HP HTTP"` · `"SERVER: EPSON_Linux UPnP" "200 OK"` · `ssl:"Xerox Generic Root"`
