# LSL University Network – Expanded Infrastructure Plan

## Context

The current `.pkt` file (`LSL_University_Network_completed_v1.pkt`) has 18 devices: 1 router (R1/2911), 4 access switches (SW-Admin/Faculty/Lab/Hostel), 1 server (SRV1), and 12 PCs (3 per dept). All core configs are done: VLANs 10/20/30/40, Router-on-a-Stick, DHCP, ACL ADMIN-PROTECT, router passwords, DNS+HTTP on server.

**Goal:** Expand to ~35 devices by adding a proper Distribution layer, wireless APs, internet cloud, a second server, more PCs, and completing missing features like NAT and VLAN 50 — making this a proper 3-tier hierarchical university network.

---

## What's Missing from Current State vs. Full Design

| Feature | Current | Target |
|---|---|---|
| Distribution switch | ❌ Missing | ✅ Add SW-DIST |
| Wireless APs | ❌ Missing | ✅ Add AP1, AP2 |
| Internet/Cloud | ❌ Missing | ✅ Add Cloud + NAT |
| VLAN 50 (Hostel WiFi) | ❌ Missing | ✅ Add VLAN 50 |
| PCs per dept | 3 | 5 |
| Servers | 1 (DNS/HTTP) | 2 (+ FTP server) |
| Wireless laptops | 0 | 4 (2 per AP) |
| Topology | Flat (R1 → switches) | Hierarchical (R1 → SW-DIST → switches) |

---

## New Device List (52 total)

### Infrastructure
| # | Device | Model | Role |
|---|---|---|---|
| 1 | R1 | Cisco 2911 | Core router, ROAS, DHCP, NAT, ACL |
| 2 | SW-DIST | Cisco 2960-24TT | Distribution switch (trunk aggregator) |
| 3 | SW-Admin | Cisco 2960-24TT | Admin access switch |
| 4 | SW-Faculty | Cisco 2960-24TT | Faculty access switch |
| 5 | SW-Lab | Cisco 2960-24TT | Lab/CS access switch |
| 6 | SW-Hostel | Cisco 2960-24TT | Hostel access switch |
| 7 | SW-Library | Cisco 2960-24TT | Library access switch (NEW) |
| 8 | SW-IT | Cisco 2960-24TT | IT Dept access switch (NEW) |
| 9 | SW-Mgmt | Cisco 2960-24TT | Management/Principal switch (NEW) |
| 10 | Cloud | Cloud-PT | Simulates ISP/Internet |

### Servers
| # | Device | Model | IP | Role |
|---|---|---|---|---|
| 11 | SRV1 | Server-PT | 192.168.10.100 | DNS / HTTP / Web |
| 12 | SRV2 | Server-PT | 192.168.10.101 | FTP / File server (NEW) |

### End Devices — Existing Departments (5 PCs each)
| # | Device | VLAN | IP |
|---|---|---|---|
| 13–17 | Admin-PC1–5 | 10 | DHCP .11–.15 |
| 18–22 | Faculty-PC1–5 | 20 | DHCP .11–.15 |
| 23–27 | Lab-PC1–5 | 30 | DHCP .11–.15 |
| 28–32 | Hostel-PC1–5 | 40 | DHCP .11–.15 |

### End Devices — New Departments (NEW)
| # | Device | VLAN | IP | Dept |
|---|---|---|---|---|
| 33–37 | Library-PC1–5 | 60 | DHCP .11–.15 | Library |
| 38–42 | IT-PC1–5 | 70 | DHCP .11–.15 | IT Dept |
| 43–45 | Mgmt-PC1–3 | 80 | DHCP .11–.13 | Management |

### Wireless (NEW)
| # | Device | Model | SSID | VLAN |
|---|---|---|---|---|
| 46 | AP1 | WRT300N | LSL_Students | 30 |
| 47 | AP2 | WRT300N | LSL_Hostel | 50 |
| 48 | AP3 | WRT300N | LSL_Library | 60 |
| 49 | AP4 | WRT300N | LSL_Guest | 90 |
| 50–51 | Laptop1–2 | Laptop-PT | LSL_Students clients | 30 |
| 52 | Laptop3 | Laptop-PT | LSL_Hostel client | 50 |

---

## Expanded Topology (Logical)

```
                         [Cloud/Internet]
                                |
                          [R1 – Cisco 2911]
                                |  (Gi0/0 → SW-DIST trunk, all VLANs)
                         [SW-DIST – 2960]
          /        /        |        |        \       \       \
    [SW-Admin] [SW-Faculty] [SW-Lab] [SW-Hostel] [SW-Library] [SW-IT] [SW-Mgmt]
    VLAN 10    VLAN 20     VLAN 30   VLAN 40    VLAN 60      VLAN 70  VLAN 80
    |||||      |||||       |||||     |||||       |||||         |||||    |||
   5 PCs      5 PCs       5 PCs    5 PCs       5 PCs         5 PCs   3 PCs
    |                      |  |       |            |
   SRV1                  AP1 5PCs   AP2           AP3
   SRV2               (L1,L2)      (L3)
                                              AP4 (Guest VLAN 90)
```

**Key topology changes:**
- SW-Hostel now connects up to SW-DIST (not sideways to SW-Lab)
- 3 new access switches: SW-Library, SW-IT, SW-Mgmt
- All 7 access switches hang off SW-DIST (use Fa0/1–Fa0/7)
- 4 wireless APs: Students, Hostel, Library, Guest

---

## IP Addressing – Expanded (9 VLANs)

| VLAN | Dept | Subnet | Gateway | DHCP Range | Static Devices |
|---|---|---|---|---|---|
| 10 | Admin | 192.168.10.0/24 | 192.168.10.1 | .11–.254 | SRV1: .100, SRV2: .101 |
| 20 | Faculty | 192.168.20.0/24 | 192.168.20.1 | .11–.254 | — |
| 30 | Lab/Students | 192.168.30.0/24 | 192.168.30.1 | .11–.254 | — |
| 40 | Hostel (wired) | 192.168.40.0/24 | 192.168.40.1 | .11–.254 | — |
| 50 | Hostel (WiFi) | 192.168.50.0/24 | 192.168.50.1 | .11–.254 | — |
| 60 | Library | 192.168.60.0/24 | 192.168.60.1 | .11–.254 | — |
| 70 | IT Dept | 192.168.70.0/24 | 192.168.70.1 | .11–.254 | — |
| 80 | Management | 192.168.80.0/24 | 192.168.80.1 | .11–.254 | — |
| 90 | Guest WiFi | 192.168.90.0/24 | 192.168.90.1 | .11–.254 | — |

---

## Phase-by-Phase Build Plan (in Cisco Packet Tracer)

### Phase 1 – Update Topology (Device Placement)

1. **Add SW-DIST** (2960-24TT) — place between R1 and the 4 access switches
2. **Add Cloud-PT** — place above/beside R1
3. **Add SRV2** (Server-PT) — place near SRV1, connected to SW-Admin
4. **Add AP1** near SW-Lab, **AP2** near SW-Hostel
5. **Add 2 more PCs** to each department (PC4, PC5)
6. **Add 4 Laptops** — 2 per AP (remove Ethernet card, add WPC300N wireless NIC)

### Phase 2 – Re-Cable (Updated Connections)

| From | Port | To | Port | Cable |
|---|---|---|---|---|
| R1 | Gi0/0 | SW-DIST | Gi0/1 | Straight-Through |
| R1 | Gi0/1 | Cloud | Coax/Serial | Straight-Through |
| SW-DIST | Fa0/1 | SW-Admin | Gi0/1 | Straight-Through |
| SW-DIST | Fa0/2 | SW-Faculty | Gi0/1 | Straight-Through |
| SW-DIST | Fa0/3 | SW-Lab | Gi0/1 | Straight-Through |
| SW-DIST | Fa0/4 | SW-Hostel | Gi0/1 | Straight-Through |
| SW-Admin | Fa0/4, 0/5 | Admin-PC4, PC5 | Fe0 | Straight-Through |
| SW-Admin | Fa0/22 | SRV2 | Fe0 | Straight-Through |
| SW-Faculty | Fa0/4, 0/5 | Faculty-PC4, PC5 | Fe0 | Straight-Through |
| SW-Lab | Fa0/4, 0/5 | Lab-PC4, PC5 | Fe0 | Straight-Through |
| SW-Lab | Fa0/6 | AP1 | Port 1 | Straight-Through |
| SW-Hostel | Fa0/4, 0/5 | Hostel-PC4, PC5 | Fe0 | Straight-Through |
| SW-Hostel | Fa0/6 | AP2 | Port 1 | Straight-Through |

> Remove the old direct links from R1 to SW-Admin/Lab/Faculty. Remove SW-Lab → SW-Hostel crossover.

### Phase 3 – Configure SW-DIST (New)

```
enable
configure terminal
hostname SW-DIST

vlan 10
 name Admin
vlan 20
 name Faculty
vlan 30
 name Lab
vlan 40
 name Hostel
vlan 50
 name HostelWiFi
vlan 60
 name Library
vlan 70
 name IT-Dept
vlan 80
 name Management
vlan 90
 name GuestWiFi
exit

! Trunk to R1
interface GigabitEthernet0/1
 switchport mode trunk
 switchport trunk allowed vlan 10,20,30,40,50,60,70,80,90
 exit

! Trunk to SW-Admin (VLAN 10)
interface FastEthernet0/1
 switchport mode trunk
 switchport trunk allowed vlan 10
 exit
! Trunk to SW-Faculty (VLAN 20)
interface FastEthernet0/2
 switchport mode trunk
 switchport trunk allowed vlan 20
 exit
! Trunk to SW-Lab (VLAN 30)
interface FastEthernet0/3
 switchport mode trunk
 switchport trunk allowed vlan 30
 exit
! Trunk to SW-Hostel (VLAN 40,50)
interface FastEthernet0/4
 switchport mode trunk
 switchport trunk allowed vlan 40,50
 exit
! Trunk to SW-Library (VLAN 60)
interface FastEthernet0/5
 switchport mode trunk
 switchport trunk allowed vlan 60
 exit
! Trunk to SW-IT (VLAN 70)
interface FastEthernet0/6
 switchport mode trunk
 switchport trunk allowed vlan 70
 exit
! Trunk to SW-Mgmt (VLAN 80)
interface FastEthernet0/7
 switchport mode trunk
 switchport trunk allowed vlan 80
 exit

end
write memory
```

### Phase 4 – Update Access Switches

**SW-Admin** — change uplink from R1 to SW-DIST, add ports 4–5 for new PCs, add Fa0/22 for SRV2:
```
! Change trunk to SW-DIST (already Gi0/1, no change needed to trunk config)
interface range FastEthernet0/4-5
 switchport mode access
 switchport access vlan 10
 exit
interface FastEthernet0/22
 switchport mode access
 switchport access vlan 10
 exit
end
write memory
```

**SW-Faculty** — add ports 4–5:
```
interface range FastEthernet0/4-5
 switchport mode access
 switchport access vlan 20
 exit
end
write memory
```

**SW-Lab** — add ports 4–5 for PCs, port 6 for AP1 (VLAN 30):
```
interface range FastEthernet0/4-5
 switchport mode access
 switchport access vlan 30
 exit
interface FastEthernet0/6
 switchport mode access
 switchport access vlan 30
 exit
! Remove old trunk to SW-Hostel on Gi0/2
interface GigabitEthernet0/2
 no switchport mode trunk
 shutdown
 exit
end
write memory
```

**SW-Hostel** — change uplink from SW-Lab to SW-DIST (now on Gi0/1), add ports 4–5, port 6 for AP2 (VLAN 40):
```
! Old uplink was on Gi0/2 (from SW-Lab), new is Gi0/1 (to SW-DIST)
no interface GigabitEthernet0/2
interface GigabitEthernet0/1
 switchport mode trunk
 switchport trunk allowed vlan 40,50
 exit
interface range FastEthernet0/4-5
 switchport mode access
 switchport access vlan 40
 exit
interface FastEthernet0/6
 switchport mode access
 switchport access vlan 40
 exit
end
write memory
```

### Phase 5 – Update Router R1

```
enable
configure terminal

! Remove old multi-interface config (was Gi0/0 → Admin, Gi0/1 → Lab, Gi0/2 → Faculty)
! Now ALL VLANs go through single Gi0/0 trunk to SW-DIST

interface GigabitEthernet0/0
 no ip address
 no shutdown
 exit

interface GigabitEthernet0/0.10
 encapsulation dot1Q 10
 ip address 192.168.10.1 255.255.255.0
 ip access-group ADMIN-PROTECT in
 ip nat inside
 no shutdown
 exit

interface GigabitEthernet0/0.20
 encapsulation dot1Q 20
 ip address 192.168.20.1 255.255.255.0
 ip nat inside
 no shutdown
 exit

interface GigabitEthernet0/0.30
 encapsulation dot1Q 30
 ip address 192.168.30.1 255.255.255.0
 ip nat inside
 no shutdown
 exit

interface GigabitEthernet0/0.40
 encapsulation dot1Q 40
 ip address 192.168.40.1 255.255.255.0
 ip nat inside
 no shutdown
 exit

interface GigabitEthernet0/0.50
 encapsulation dot1Q 50
 ip address 192.168.50.1 255.255.255.0
 ip nat inside
 no shutdown
 exit

! Internet uplink
interface GigabitEthernet0/1
 ip address dhcp
 ip nat outside
 no shutdown
 exit

! Remove old sub-interfaces that are no longer needed
no interface GigabitEthernet0/1.30
no interface GigabitEthernet0/1.40
no interface GigabitEthernet0/2.20

! Add VLAN 50 DHCP pool
ip dhcp excluded-address 192.168.50.1 192.168.50.10
ip dhcp pool HOSTELWIFI
 network 192.168.50.0 255.255.255.0
 default-router 192.168.50.1
 dns-server 192.168.10.100
 exit

! NAT
access-list 1 permit 192.168.0.0 0.0.255.255
ip nat inside source list 1 interface GigabitEthernet0/1 overload

end
write memory
```

### Phase 6 – Configure SRV2 (FTP Server)

- Static IP: `192.168.10.101` / mask `255.255.255.0` / GW `192.168.10.1` / DNS `192.168.10.100`
- Services → FTP: Turn ON, add user `admin` / password `admin`
- Services → HTTP: Can be OFF (SRV1 handles web)

### Phase 7 – Configure New Department Switches (Library, IT, Management)

**SW-Library** (VLAN 60, connect to SW-DIST Fa0/5):
```
enable
configure terminal
hostname SW-Library
vlan 60
 name Library
exit
interface GigabitEthernet0/1
 switchport mode trunk
 switchport trunk allowed vlan 60
 exit
interface range FastEthernet0/1-5
 switchport mode access
 switchport access vlan 60
 exit
! Port for AP3 (Library WiFi)
interface FastEthernet0/6
 switchport mode access
 switchport access vlan 60
 exit
end
write memory
```

**SW-IT** (VLAN 70, connect to SW-DIST Fa0/6):
```
enable
configure terminal
hostname SW-IT
vlan 70
 name IT-Dept
exit
interface GigabitEthernet0/1
 switchport mode trunk
 switchport trunk allowed vlan 70
 exit
interface range FastEthernet0/1-5
 switchport mode access
 switchport access vlan 70
 exit
end
write memory
```

**SW-Mgmt** (VLAN 80, connect to SW-DIST Fa0/7):
```
enable
configure terminal
hostname SW-Mgmt
vlan 80
 name Management
exit
interface GigabitEthernet0/1
 switchport mode trunk
 switchport trunk allowed vlan 80
 exit
interface range FastEthernet0/1-3
 switchport mode access
 switchport access vlan 80
 exit
end
write memory
```

### Phase 8 – Update Router R1 (Add New VLANs)

Add these sub-interfaces to the existing R1 config after the existing .40/.50:
```
interface GigabitEthernet0/0.60
 encapsulation dot1Q 60
 ip address 192.168.60.1 255.255.255.0
 ip nat inside
 no shutdown
 exit

interface GigabitEthernet0/0.70
 encapsulation dot1Q 70
 ip address 192.168.70.1 255.255.255.0
 ip nat inside
 no shutdown
 exit

interface GigabitEthernet0/0.80
 encapsulation dot1Q 80
 ip address 192.168.80.1 255.255.255.0
 ip nat inside
 no shutdown
 exit

interface GigabitEthernet0/0.90
 encapsulation dot1Q 90
 ip address 192.168.90.1 255.255.255.0
 ip nat inside
 no shutdown
 exit

! Add DHCP pools for new VLANs
ip dhcp excluded-address 192.168.60.1 192.168.60.10
ip dhcp pool LIBRARY
 network 192.168.60.0 255.255.255.0
 default-router 192.168.60.1
 dns-server 192.168.10.100
 exit

ip dhcp excluded-address 192.168.70.1 192.168.70.10
ip dhcp pool ITDEPT
 network 192.168.70.0 255.255.255.0
 default-router 192.168.70.1
 dns-server 192.168.10.100
 exit

ip dhcp excluded-address 192.168.80.1 192.168.80.10
ip dhcp pool MANAGEMENT
 network 192.168.80.0 255.255.255.0
 default-router 192.168.80.1
 dns-server 192.168.10.100
 exit

ip dhcp excluded-address 192.168.90.1 192.168.90.10
ip dhcp pool GUEST
 network 192.168.90.0 255.255.255.0
 default-router 192.168.90.1
 dns-server 8.8.8.8
 exit

! Update ACL — also block new depts from Admin as needed
ip access-list extended ADMIN-PROTECT
 deny ip 192.168.30.0 0.0.0.255 192.168.10.0 0.0.0.255
 deny ip 192.168.40.0 0.0.0.255 192.168.10.0 0.0.0.255
 deny ip 192.168.90.0 0.0.0.255 192.168.10.0 0.0.0.255
 permit ip any any
 exit

! Block Guest WiFi from all internal subnets
ip access-list extended GUEST-ISOLATE
 deny ip 192.168.90.0 0.0.0.255 192.168.0.0 0.0.255.255
 permit ip 192.168.90.0 0.0.0.255 any
 exit

interface GigabitEthernet0/0.90
 ip access-group GUEST-ISOLATE in
 exit

end
write memory
```

### Phase 9 – Configure Wireless APs

**AP1** (near SW-Lab, on VLAN 30):
- SSID: `LSL_Students` | WPA2-PSK | Passphrase: `LSLstudent2026`
- Connect AP1 to SW-Lab Fa0/6

**AP2** (near SW-Hostel, on VLAN 40/50):
- SSID: `LSL_Hostel` | WPA2-PSK | Passphrase: `LSLhostel2026`
- Connect AP2 to SW-Hostel Fa0/6

**AP3** (near SW-Library, on VLAN 60):
- SSID: `LSL_Library` | WPA2-PSK | Passphrase: `LSLlibrary2026`
- Connect AP3 to SW-Library Fa0/6

**AP4** (near entrance/canteen, on VLAN 90 — Guest):
- SSID: `LSL_Guest` | WPA2-PSK | Passphrase: `LSLguest2026`
- Connect AP4 directly to SW-DIST on a dedicated access port set to VLAN 90

**Wireless Laptops:**
1. Click laptop → Physical tab
2. Power off → Remove Ethernet NIC → Add WPC300N wireless NIC → Power on
3. Config → Wireless → Select SSID → Enter passphrase
4. Desktop → IP Config → DHCP

### Phase 10 – Port Security (Bonus, on All Access Switches)

Add to each access switch on wired PC ports:
```
interface range FastEthernet0/1-5
 switchport port-security
 switchport port-security maximum 1
 switchport port-security violation shutdown
 exit
```

---

## Updated IP Addressing Table

| Device | Interface | IP | GW | DNS |
|---|---|---|---|---|
| R1 | Gi0/0.10 | 192.168.10.1/24 | — | — |
| R1 | Gi0/0.20 | 192.168.20.1/24 | — | — |
| R1 | Gi0/0.30 | 192.168.30.1/24 | — | — |
| R1 | Gi0/0.40 | 192.168.40.1/24 | — | — |
| R1 | Gi0/0.50 | 192.168.50.1/24 | — | — |
| R1 | Gi0/0.60 | 192.168.60.1/24 | — | — |
| R1 | Gi0/0.70 | 192.168.70.1/24 | — | — |
| R1 | Gi0/0.80 | 192.168.80.1/24 | — | — |
| R1 | Gi0/0.90 | 192.168.90.1/24 | — | — |
| R1 | Gi0/1 | DHCP (from Cloud) | — | — |
| SRV1 | Fe0 | 192.168.10.100/24 | 192.168.10.1 | 192.168.10.100 |
| SRV2 | Fe0 | 192.168.10.101/24 | 192.168.10.1 | 192.168.10.100 |
| Admin-PC1–5 | Fe0 | DHCP (.11–.15) | 192.168.10.1 | 192.168.10.100 |
| Faculty-PC1–5 | Fe0 | DHCP (.11–.15) | 192.168.20.1 | 192.168.10.100 |
| Lab-PC1–5 | Fe0 | DHCP (.11–.15) | 192.168.30.1 | 192.168.10.100 |
| Hostel-PC1–5 | Fe0 | DHCP (.11–.15) | 192.168.40.1 | 192.168.10.100 |
| Library-PC1–5 | Fe0 | DHCP (.11–.15) | 192.168.60.1 | 192.168.10.100 |
| IT-PC1–5 | Fe0 | DHCP (.11–.15) | 192.168.70.1 | 192.168.10.100 |
| Mgmt-PC1–3 | Fe0 | DHCP (.11–.13) | 192.168.80.1 | 192.168.10.100 |
| Laptop1–2 | Wireless | DHCP from VLAN30 | 192.168.30.1 | 192.168.10.100 |
| Laptop3 | Wireless | DHCP from VLAN50 | 192.168.50.1 | 192.168.10.100 |

---

## Files to Update

| File | Change |
|---|---|
| `by_me_cisco/LSL_University_Network_completed_v1.pkt` | Primary file — rebuild with expanded topology |
| `LSL University Smart College Network/Core-Router.cfg` | Add VLAN 50 sub-interface + NAT config |
| `LSL University Smart College Network/SW-DIST.cfg` | New file — distribution switch config |
| `output/LSL_University_Network/ip_addressing_table.txt` | Add new devices |

---

## Verification Tests

| Test | Command | Expected |
|---|---|---|
| Admin ↔ Faculty (inter-VLAN) | `ping 192.168.20.11` from Admin-PC1 | Reply |
| Admin ↔ Library (inter-VLAN) | `ping 192.168.60.11` from Admin-PC1 | Reply |
| Lab → Admin (ACL block) | `ping 192.168.10.11` from Lab-PC1 | Timeout |
| Hostel → Admin (ACL block) | `ping 192.168.10.11` from Hostel-PC1 | Timeout |
| Guest → Admin (ACL block) | `ping 192.168.10.11` from AP4 client | Timeout |
| Guest → internal (isolated) | `ping 192.168.20.11` from Guest laptop | Timeout |
| IT PC ↔ Faculty PC | `ping 192.168.20.11` from IT-PC1 | Reply |
| Mgmt ↔ Admin (permitted) | `ping 192.168.10.11` from Mgmt-PC1 | Reply |
| Any PC → SRV1 | `ping 192.168.10.100` | Reply |
| Any PC → SRV2 (FTP) | `ping 192.168.10.101` | Reply |
| DHCP on new depts | `ipconfig` on Library/IT/Mgmt PCs | IP in correct subnet (.60/.70/.80) |
| Wireless Students | Laptop1 ping Lab-PC1 | Reply (same VLAN 30) |
| Wireless Library | Library WiFi laptop ping Library-PC1 | Reply |
| Web browser | `http://192.168.10.100` | "Welcome to LSL University!" |
| R1 interfaces | `show ip interface brief` on R1 | All 9 sub-ints up/up |
| VLANs | `show vlan brief` on SW-DIST | VLANs 10,20,30,40,50,60,70,80,90 active |
| DHCP bindings | `show ip dhcp binding` on R1 | All PCs listed with IPs |
