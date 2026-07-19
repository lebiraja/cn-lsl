# 📡 LSL University – Cisco Packet Tracer Expanded Network Guide
### Computer Networks IA3 | Smart College Network Implementation (Extended Infrastructure)

**Course:** Computer Networks (23DC2008) | **Semester:** VI  
**Instructor:** Mr. Rahul R  
**Total Devices:** 52 | **VLANs:** 9 | **Network:** 192.168.0.0/16

---

> **⚠️ BEFORE YOU START:**
> 1. Save your Packet Tracer file as `LSL_University_Network_Expanded.pkt` right away
> 2. Save frequently (Ctrl+S) throughout this guide
> 3. This guide expands the basic 18-device network to 52 devices with 3 new departments, a distribution layer, wireless APs, and guest network
> 4. **Time estimate:** 2–3 hours to complete all phases

---

## 📐 NETWORK OVERVIEW (What You're Building)

### Expanded Hierarchical Topology

```
                                [Cloud/Internet]
                                      |
                              [R1 – Cisco 2911]
                              (Core Router)
                                      |
                      (GigabitEthernet0/0 trunk)
                                      |
                         ═════════════════════════
                         ║  SW-DIST (2960-24TT) ║
                         ║ Distribution Switch  ║
                         ═════════════════════════
            /        /       |      |      \      \      \
       [SW-Admin] [SW-Faculty] [SW-Lab] [SW-Hostel] [SW-Library] [SW-IT] [SW-Mgmt]
       VLAN 10    VLAN 20     VLAN 30   VLAN 40    VLAN 60      VLAN 70  VLAN 80
       |||||      |||||       |||||     |||||       |||||        |||||    |||
      5 PCs      5 PCs       5 PCs    5 PCs       5 PCs        5 PCs   3 PCs
       |                      | |       |            |
      SRV1                  AP1 5PCs   AP2          AP3
      SRV2              (Laptop1,2)  (Laptop3)
                        (VLAN 30)    (VLAN 50)

                        AP4 (Guest VLAN 90)
                        Connected to SW-DIST
```

---

## 📋 COMPLETE DEVICE LIST (52 Total)

### Infrastructure Layer (10 devices)

| # | Device | Model | IP/Role |
|---|--------|-------|---------|
| 1 | R1 | Cisco 2911 | Core Router, ROAS, DHCP, NAT, ACL |
| 2 | SW-DIST | Cisco 2960-24TT | Distribution switch (trunk hub) |
| 3 | SW-Admin | Cisco 2960-24TT | Admin VLAN 10 access switch |
| 4 | SW-Faculty | Cisco 2960-24TT | Faculty VLAN 20 access switch |
| 5 | SW-Lab | Cisco 2960-24TT | Lab VLAN 30 access switch |
| 6 | SW-Hostel | Cisco 2960-24TT | Hostel VLAN 40 access switch |
| 7 | SW-Library | Cisco 2960-24TT | **NEW** Library VLAN 60 access switch |
| 8 | SW-IT | Cisco 2960-24TT | **NEW** IT Dept VLAN 70 access switch |
| 9 | SW-Mgmt | Cisco 2960-24TT | **NEW** Management VLAN 80 access switch |
| 10 | Cloud | Cloud-PT | Internet/ISP simulation |

### Server Layer (2 devices)

| # | Device | Model | IP | Role |
|---|--------|-------|-------|------|
| 11 | SRV1 | Server-PT | 192.168.10.100 | DNS / HTTP (Web server) |
| 12 | SRV2 | Server-PT | 192.168.10.101 | **NEW** FTP / File server |

### Admin Department (5 devices) – VLAN 10

| # | Device | Type | IP |
|---|--------|------|-----|
| 13 | Admin-PC1 | PC-PT | 192.168.10.11 (DHCP) |
| 14 | Admin-PC2 | PC-PT | 192.168.10.12 (DHCP) |
| 15 | Admin-PC3 | PC-PT | 192.168.10.13 (DHCP) |
| 16 | Admin-PC4 | PC-PT | **NEW** 192.168.10.14 (DHCP) |
| 17 | Admin-PC5 | PC-PT | **NEW** 192.168.10.15 (DHCP) |

### Faculty Department (5 devices) – VLAN 20

| # | Device | Type | IP |
|---|--------|------|-----|
| 18 | Faculty-PC1 | PC-PT | 192.168.20.11 (DHCP) |
| 19 | Faculty-PC2 | PC-PT | 192.168.20.12 (DHCP) |
| 20 | Faculty-PC3 | PC-PT | 192.168.20.13 (DHCP) |
| 21 | Faculty-PC4 | PC-PT | **NEW** 192.168.20.14 (DHCP) |
| 22 | Faculty-PC5 | PC-PT | **NEW** 192.168.20.15 (DHCP) |

### Lab/Students Department (5 devices) – VLAN 30

| # | Device | Type | IP |
|---|--------|------|-----|
| 23 | Lab-PC1 | PC-PT | 192.168.30.11 (DHCP) |
| 24 | Lab-PC2 | PC-PT | 192.168.30.12 (DHCP) |
| 25 | Lab-PC3 | PC-PT | 192.168.30.13 (DHCP) |
| 26 | Lab-PC4 | PC-PT | **NEW** 192.168.30.14 (DHCP) |
| 27 | Lab-PC5 | PC-PT | **NEW** 192.168.30.15 (DHCP) |

### Hostel Department (5 devices) – VLAN 40

| # | Device | Type | IP |
|---|--------|------|-----|
| 28 | Hostel-PC1 | PC-PT | 192.168.40.11 (DHCP) |
| 29 | Hostel-PC2 | PC-PT | 192.168.40.12 (DHCP) |
| 30 | Hostel-PC3 | PC-PT | 192.168.40.13 (DHCP) |
| 31 | Hostel-PC4 | PC-PT | **NEW** 192.168.40.14 (DHCP) |
| 32 | Hostel-PC5 | PC-PT | **NEW** 192.168.40.15 (DHCP) |

### Library Department (5 devices) – VLAN 60 **NEW**

| # | Device | Type | IP |
|---|--------|------|-----|
| 33 | Library-PC1 | PC-PT | 192.168.60.11 (DHCP) |
| 34 | Library-PC2 | PC-PT | 192.168.60.12 (DHCP) |
| 35 | Library-PC3 | PC-PT | 192.168.60.13 (DHCP) |
| 36 | Library-PC4 | PC-PT | 192.168.60.14 (DHCP) |
| 37 | Library-PC5 | PC-PT | 192.168.60.15 (DHCP) |

### IT Department (5 devices) – VLAN 70 **NEW**

| # | Device | Type | IP |
|---|--------|------|-----|
| 38 | IT-PC1 | PC-PT | 192.168.70.11 (DHCP) |
| 39 | IT-PC2 | PC-PT | 192.168.70.12 (DHCP) |
| 40 | IT-PC3 | PC-PT | 192.168.70.13 (DHCP) |
| 41 | IT-PC4 | PC-PT | 192.168.70.14 (DHCP) |
| 42 | IT-PC5 | PC-PT | 192.168.70.15 (DHCP) |

### Management Department (3 devices) – VLAN 80 **NEW**

| # | Device | Type | IP |
|---|--------|------|-----|
| 43 | Mgmt-PC1 | PC-PT | 192.168.80.11 (DHCP) |
| 44 | Mgmt-PC2 | PC-PT | 192.168.80.12 (DHCP) |
| 45 | Mgmt-PC3 | PC-PT | 192.168.80.13 (DHCP) |

### Wireless Access Points (4 devices) **NEW**

| # | Device | Model | SSID | VLAN | Passphrase |
|---|--------|-------|------|------|-----------|
| 46 | AP1 | WRT300N | LSL_Students | 30 | LSLstudent2026 |
| 47 | AP2 | WRT300N | LSL_Hostel | 50 | LSLhostel2026 |
| 48 | AP3 | WRT300N | LSL_Library | 60 | LSLlibrary2026 |
| 49 | AP4 | WRT300N | LSL_Guest | 90 | LSLguest2026 |

### Wireless Clients (3 devices) **NEW**

| # | Device | Type | AP | VLAN | IP |
|---|--------|------|----|----|-----|
| 50 | Laptop1 | Laptop-PT | AP1 | 30 | DHCP |
| 51 | Laptop2 | Laptop-PT | AP1 | 30 | DHCP |
| 52 | Laptop3 | Laptop-PT | AP2 | 50 | DHCP |

---

## 🗂️ IP ADDRESSING & VLAN PLAN

| VLAN | Dept | Subnet | Gateway | DNS | Notes |
|------|------|--------|---------|-----|-------|
| 10 | Admin | 192.168.10.0/24 | 192.168.10.1 | 192.168.10.100 | Servers (SRV1, SRV2) |
| 20 | Faculty | 192.168.20.0/24 | 192.168.20.1 | 192.168.10.100 | |
| 30 | Lab/Students | 192.168.30.0/24 | 192.168.30.1 | 192.168.10.100 | AP1 (WiFi) |
| 40 | Hostel (wired) | 192.168.40.0/24 | 192.168.40.1 | 192.168.10.100 | |
| 50 | Hostel (WiFi) | 192.168.50.0/24 | 192.168.50.1 | 192.168.10.100 | AP2 (WiFi) |
| 60 | Library | 192.168.60.0/24 | 192.168.60.1 | 192.168.10.100 | **NEW** AP3 (WiFi) |
| 70 | IT Dept | 192.168.70.0/24 | 192.168.70.1 | 192.168.10.100 | **NEW** |
| 80 | Management | 192.168.80.0/24 | 192.168.80.1 | 192.168.10.100 | **NEW** |
| 90 | Guest WiFi | 192.168.90.0/24 | 192.168.90.1 | 8.8.8.8 | **NEW** AP4 (isolated) |

**DHCP Excluded Range (all VLANs):** .1–.10  
**Dynamic DHCP Range:** .11–.254

---

---

# ══ PHASE 1: OPEN PACKET TRACER & PLACE DEVICES ══

## Step 1.1 – Open Cisco Packet Tracer

1. Double-click the **Cisco Packet Tracer** icon on your desktop (or search in Start Menu)
2. Log in with your **Cisco NetAcad credentials** if prompted
3. Click **File → New** to open a blank workspace
4. Immediately click **File → Save As** and name it: `LSL_University_Network_Expanded.pkt`

> ⚠️ **Save frequently throughout this guide (Ctrl+S)**

---

## Step 1.2 – Place the Core Router (R1)

1. At the **bottom-left panel**, click **Network Devices** icon
2. Click **Routers** in the sub-category
3. Find **2911** in the device list
4. **Click and drag** the 2911 router to the **center-top** of the canvas
5. **Double-click** the router to rename it:
   - Go to **Config** tab
   - Change **Display Name** to: `R1`
   - Change **Hostname** to: `R1`
   - Click **OK**

---

## Step 1.3 – Place the Distribution Switch (SW-DIST)

1. Click **Network Devices → Switches**
2. Find **2960-24TT** in the list
3. Drag it to the **center** of the canvas (below R1)
4. **Double-click** to rename:
   - **Display Name:** `SW-DIST`
   - **Hostname:** `SW-DIST`

---

## Step 1.4 – Place the 7 Access Switches

1. Click **Network Devices → Switches**
2. Find **2960-24TT** and drag **7 copies** in a **row below SW-DIST**:

| Switch | Position | VLAN |
|--------|----------|------|
| SW-Admin | Far left | 10 |
| SW-Faculty | Center-left | 20 |
| SW-Lab | Center | 30 |
| SW-Hostel | Center-right | 40 |
| SW-Library | Right | 60 |
| SW-IT | Far right | 70 |
| SW-Mgmt | Far far right | 80 |

3. **Label each switch** by double-clicking:
   - **Config tab → Display Name → type switch name**

---

## Step 1.5 – Place the Cloud (Internet)

1. Click **Network Devices → Other**
2. Find **Cloud**
3. Drag it to the **top-right** of the canvas
4. **Double-click** → **Display Name:** `Cloud`

---

## Step 1.6 – Place the Servers (SRV1 & SRV2)

1. Click **End Devices**
2. Find **Server-PT**
3. Drag **2 copies** to the **top-left area**, near R1:
   - First server: Rename to `SRV1`
   - Second server: Rename to `SRV2`

---

## Step 1.7 – Place PCs by Department (31 total)

For each department, place 5 PCs near its access switch:

### Admin Department (5 PCs near SW-Admin)
1. Click **End Devices → PC-PT**
2. Drag 5 PCs near SW-Admin
3. Rename them: `Admin-PC1`, `Admin-PC2`, `Admin-PC3`, `Admin-PC4`, `Admin-PC5`

### Faculty Department (5 PCs near SW-Faculty)
- Rename: `Faculty-PC1` through `Faculty-PC5`

### Lab Department (5 PCs near SW-Lab)
- Rename: `Lab-PC1` through `Lab-PC5`

### Hostel Department (5 PCs near SW-Hostel)
- Rename: `Hostel-PC1` through `Hostel-PC5`

### Library Department (5 PCs near SW-Library)
- Rename: `Library-PC1` through `Library-PC5`

### IT Department (5 PCs near SW-IT)
- Rename: `IT-PC1` through `IT-PC5`

### Management Department (3 PCs near SW-Mgmt)
- Rename: `Mgmt-PC1`, `Mgmt-PC2`, `Mgmt-PC3`

---

## Step 1.8 – Place Wireless Access Points (4 APs)

1. Click **Network Devices → Wireless Devices**
2. Find **WRT300N** (wireless AP/router)
3. Drag **4 copies** near their respective switches:

| AP | Position | SSID | VLAN |
|----|----------|------|------|
| AP1 | Near SW-Lab | LSL_Students | 30 |
| AP2 | Near SW-Hostel | LSL_Hostel | 50 |
| AP3 | Near SW-Library | LSL_Library | 60 |
| AP4 | Separate (canteen area) | LSL_Guest | 90 |

4. Rename each: `AP1`, `AP2`, `AP3`, `AP4`

---

## Step 1.9 – Place Wireless Clients (3 Laptops)

1. Click **End Devices**
2. Find **Laptop-PT**
3. Drag **3 laptops**:
   - 2 near AP1 (Students WiFi)
   - 1 near AP2 (Hostel WiFi)
4. Rename: `Laptop1`, `Laptop2`, `Laptop3`

---

> ✅ **Checkpoint:** You should now have **52 devices** on the canvas. Save your file (Ctrl+S).

---

---

# ══ PHASE 2: CABLE ALL DEVICES ══

## Cable Types Reference

| Connection | Cable Type | Color |
|-----------|-----------|-------|
| PC → Switch | Copper Straight-Through | 🟠 Orange |
| Switch → Switch | Copper Straight-Through | 🟠 Orange |
| Switch → Router/Dist | Copper Straight-Through | 🟠 Orange |
| Router → Cloud | Copper Straight-Through | 🟠 Orange |
| Server → Switch | Copper Straight-Through | 🟠 Orange |
| AP → Switch | Copper Straight-Through | 🟠 Orange |

**To add a cable:**
1. Click the **lightning bolt icon** (Connections) in the bottom-left panel
2. Select cable type: **Copper Straight-Through**
3. Click the **source device**, then select the **port**
4. Click the **destination device**, then select the **port**
5. If the cable turns red/orange, wait 30 sec for STP to converge (should turn green)

---

## Step 2.1 – Connect R1 to Cloud (Internet)

| From | Port | To | Port | Cable |
|------|------|----|----|------|
| R1 | GigabitEthernet0/1 | Cloud | Any | Straight-Through |

---

## Step 2.2 – Connect R1 to SW-DIST (Trunk)

| From | Port | To | Port | Cable |
|------|------|----|----|------|
| R1 | GigabitEthernet0/0 | SW-DIST | GigabitEthernet0/1 | Straight-Through |

---

## Step 2.3 – Connect SW-DIST to All Access Switches (Trunks)

| From | Port | To | Port | Cable |
|------|------|----|----|------|
| SW-DIST | FastEthernet0/1 | SW-Admin | GigabitEthernet0/1 | Straight-Through |
| SW-DIST | FastEthernet0/2 | SW-Faculty | GigabitEthernet0/1 | Straight-Through |
| SW-DIST | FastEthernet0/3 | SW-Lab | GigabitEthernet0/1 | Straight-Through |
| SW-DIST | FastEthernet0/4 | SW-Hostel | GigabitEthernet0/1 | Straight-Through |
| SW-DIST | FastEthernet0/5 | SW-Library | GigabitEthernet0/1 | Straight-Through |
| SW-DIST | FastEthernet0/6 | SW-IT | GigabitEthernet0/1 | Straight-Through |
| SW-DIST | FastEthernet0/7 | SW-Mgmt | GigabitEthernet0/1 | Straight-Through |

---

## Step 2.4 – Connect Servers to SW-Admin

| From | Port | To | Port | Cable |
|------|------|----|----|------|
| SRV1 | FastEthernet0 | SW-Admin | FastEthernet0/22 | Straight-Through |
| SRV2 | FastEthernet0 | SW-Admin | FastEthernet0/23 | Straight-Through |

---

## Step 2.5 – Connect Admin PCs to SW-Admin

| From | Port | To | Port | Cable |
|------|------|----|----|------|
| Admin-PC1 | FastEthernet0 | SW-Admin | FastEthernet0/1 | Straight-Through |
| Admin-PC2 | FastEthernet0 | SW-Admin | FastEthernet0/2 | Straight-Through |
| Admin-PC3 | FastEthernet0 | SW-Admin | FastEthernet0/3 | Straight-Through |
| Admin-PC4 | FastEthernet0 | SW-Admin | FastEthernet0/4 | Straight-Through |
| Admin-PC5 | FastEthernet0 | SW-Admin | FastEthernet0/5 | Straight-Through |

---

## Step 2.6 – Connect Faculty PCs to SW-Faculty

| From | Port | To | Port | Cable |
|------|------|----|----|------|
| Faculty-PC1 | FastEthernet0 | SW-Faculty | FastEthernet0/1 | Straight-Through |
| Faculty-PC2 | FastEthernet0 | SW-Faculty | FastEthernet0/2 | Straight-Through |
| Faculty-PC3 | FastEthernet0 | SW-Faculty | FastEthernet0/3 | Straight-Through |
| Faculty-PC4 | FastEthernet0 | SW-Faculty | FastEthernet0/4 | Straight-Through |
| Faculty-PC5 | FastEthernet0 | SW-Faculty | FastEthernet0/5 | Straight-Through |

---

## Step 2.7 – Connect Lab PCs to SW-Lab

| From | Port | To | Port | Cable |
|------|------|----|----|------|
| Lab-PC1 | FastEthernet0 | SW-Lab | FastEthernet0/1 | Straight-Through |
| Lab-PC2 | FastEthernet0 | SW-Lab | FastEthernet0/2 | Straight-Through |
| Lab-PC3 | FastEthernet0 | SW-Lab | FastEthernet0/3 | Straight-Through |
| Lab-PC4 | FastEthernet0 | SW-Lab | FastEthernet0/4 | Straight-Through |
| Lab-PC5 | FastEthernet0 | SW-Lab | FastEthernet0/5 | Straight-Through |

---

## Step 2.8 – Connect Lab AP (AP1) to SW-Lab

| From | Port | To | Port | Cable |
|------|------|----|----|------|
| AP1 | Port 1 | SW-Lab | FastEthernet0/6 | Straight-Through |

---

## Step 2.9 – Connect Hostel PCs to SW-Hostel

| From | Port | To | Port | Cable |
|------|------|----|----|------|
| Hostel-PC1 | FastEthernet0 | SW-Hostel | FastEthernet0/1 | Straight-Through |
| Hostel-PC2 | FastEthernet0 | SW-Hostel | FastEthernet0/2 | Straight-Through |
| Hostel-PC3 | FastEthernet0 | SW-Hostel | FastEthernet0/3 | Straight-Through |
| Hostel-PC4 | FastEthernet0 | SW-Hostel | FastEthernet0/4 | Straight-Through |
| Hostel-PC5 | FastEthernet0 | SW-Hostel | FastEthernet0/5 | Straight-Through |

---

## Step 2.10 – Connect Hostel AP (AP2) to SW-Hostel

| From | Port | To | Port | Cable |
|------|------|----|----|------|
| AP2 | Port 1 | SW-Hostel | FastEthernet0/6 | Straight-Through |

---

## Step 2.11 – Connect Library PCs to SW-Library

| From | Port | To | Port | Cable |
|------|------|----|----|------|
| Library-PC1 | FastEthernet0 | SW-Library | FastEthernet0/1 | Straight-Through |
| Library-PC2 | FastEthernet0 | SW-Library | FastEthernet0/2 | Straight-Through |
| Library-PC3 | FastEthernet0 | SW-Library | FastEthernet0/3 | Straight-Through |
| Library-PC4 | FastEthernet0 | SW-Library | FastEthernet0/4 | Straight-Through |
| Library-PC5 | FastEthernet0 | SW-Library | FastEthernet0/5 | Straight-Through |

---

## Step 2.12 – Connect Library AP (AP3) to SW-Library

| From | Port | To | Port | Cable |
|------|------|----|----|------|
| AP3 | Port 1 | SW-Library | FastEthernet0/6 | Straight-Through |

---

## Step 2.13 – Connect IT PCs to SW-IT

| From | Port | To | Port | Cable |
|------|------|----|----|------|
| IT-PC1 | FastEthernet0 | SW-IT | FastEthernet0/1 | Straight-Through |
| IT-PC2 | FastEthernet0 | SW-IT | FastEthernet0/2 | Straight-Through |
| IT-PC3 | FastEthernet0 | SW-IT | FastEthernet0/3 | Straight-Through |
| IT-PC4 | FastEthernet0 | SW-IT | FastEthernet0/4 | Straight-Through |
| IT-PC5 | FastEthernet0 | SW-IT | FastEthernet0/5 | Straight-Through |

---

## Step 2.14 – Connect Management PCs to SW-Mgmt

| From | Port | To | Port | Cable |
|------|------|----|----|------|
| Mgmt-PC1 | FastEthernet0 | SW-Mgmt | FastEthernet0/1 | Straight-Through |
| Mgmt-PC2 | FastEthernet0 | SW-Mgmt | FastEthernet0/2 | Straight-Through |
| Mgmt-PC3 | FastEthernet0 | SW-Mgmt | FastEthernet0/3 | Straight-Through |

---

## Step 2.15 – Connect Guest AP (AP4) to SW-DIST (Access Port VLAN 90)

| From | Port | To | Port | Cable |
|------|------|----|----|------|
| AP4 | Port 1 | SW-DIST | FastEthernet0/8 | Straight-Through |

---

> ✅ **After all cabling:** All link lights should turn **GREEN** (may take 30 sec for STP). If any stay orange, wait longer or check cable type.

> 💾 **Save your file** (Ctrl+S)

---

---

# ══ PHASE 3: CONFIGURE SW-DIST (NEW DISTRIBUTION SWITCH) ══

## How to Open CLI on a Switch

1. **Click** on the switch
2. Go to **CLI** tab
3. Press **Enter** if prompted
4. Type your commands line by line

---

## Step 3.1 – Configure SW-DIST

Click **SW-DIST** → **CLI tab** → Type these commands (press Enter after each):

```
enable
configure terminal
hostname SW-DIST

! Create all VLANs
vlan 10
 name Admin
exit

vlan 20
 name Faculty
exit

vlan 30
 name Lab
exit

vlan 40
 name Hostel
exit

vlan 50
 name HostelWiFi
exit

vlan 60
 name Library
exit

vlan 70
 name IT-Dept
exit

vlan 80
 name Management
exit

vlan 90
 name GuestWiFi
exit

! Trunk to R1 (carries all VLANs)
interface GigabitEthernet0/1
 switchport mode trunk
 switchport trunk allowed vlan 10,20,30,40,50,60,70,80,90
 exit

! Trunk to SW-Admin (VLAN 10 only)
interface FastEthernet0/1
 switchport mode trunk
 switchport trunk allowed vlan 10
 exit

! Trunk to SW-Faculty (VLAN 20 only)
interface FastEthernet0/2
 switchport mode trunk
 switchport trunk allowed vlan 20
 exit

! Trunk to SW-Lab (VLAN 30 only)
interface FastEthernet0/3
 switchport mode trunk
 switchport trunk allowed vlan 30
 exit

! Trunk to SW-Hostel (VLAN 40, 50)
interface FastEthernet0/4
 switchport mode trunk
 switchport trunk allowed vlan 40,50
 exit

! Trunk to SW-Library (VLAN 60 only)
interface FastEthernet0/5
 switchport mode trunk
 switchport trunk allowed vlan 60
 exit

! Trunk to SW-IT (VLAN 70 only)
interface FastEthernet0/6
 switchport mode trunk
 switchport trunk allowed vlan 70
 exit

! Trunk to SW-Mgmt (VLAN 80 only)
interface FastEthernet0/7
 switchport mode trunk
 switchport trunk allowed vlan 80
 exit

! Access port for AP4 (Guest VLAN 90)
interface FastEthernet0/8
 switchport mode access
 switchport access vlan 90
 exit

end
write memory
```

> ✅ You should see: `Building configuration... [OK]`

---

---

# ══ PHASE 4: CONFIGURE THE 7 ACCESS SWITCHES ══

## Step 4.1 – Configure SW-Admin

Click **SW-Admin** → **CLI tab**:

```
enable
configure terminal
hostname SW-Admin

vlan 10
 name Admin
exit

! Trunk to SW-DIST
interface GigabitEthernet0/1
 switchport mode trunk
 switchport trunk allowed vlan 10
 exit

! Access ports for 5 PCs
interface range FastEthernet0/1-5
 switchport mode access
 switchport access vlan 10
 exit

! Ports for servers
interface FastEthernet0/22
 switchport mode access
 switchport access vlan 10
 exit

interface FastEthernet0/23
 switchport mode access
 switchport access vlan 10
 exit

end
write memory
```

---

## Step 4.2 – Configure SW-Faculty

Click **SW-Faculty** → **CLI tab**:

```
enable
configure terminal
hostname SW-Faculty

vlan 20
 name Faculty
exit

! Trunk to SW-DIST
interface GigabitEthernet0/1
 switchport mode trunk
 switchport trunk allowed vlan 20
 exit

! Access ports for 5 PCs
interface range FastEthernet0/1-5
 switchport mode access
 switchport access vlan 20
 exit

end
write memory
```

---

## Step 4.3 – Configure SW-Lab

Click **SW-Lab** → **CLI tab**:

```
enable
configure terminal
hostname SW-Lab

vlan 30
 name Lab
exit

! Trunk to SW-DIST
interface GigabitEthernet0/1
 switchport mode trunk
 switchport trunk allowed vlan 30
 exit

! Access ports for 5 PCs
interface range FastEthernet0/1-5
 switchport mode access
 switchport access vlan 30
 exit

! Access port for AP1 (WiFi)
interface FastEthernet0/6
 switchport mode access
 switchport access vlan 30
 exit

end
write memory
```

---

## Step 4.4 – Configure SW-Hostel

Click **SW-Hostel** → **CLI tab**:

```
enable
configure terminal
hostname SW-Hostel

vlan 40
 name Hostel
exit

vlan 50
 name HostelWiFi
exit

! Trunk to SW-DIST
interface GigabitEthernet0/1
 switchport mode trunk
 switchport trunk allowed vlan 40,50
 exit

! Access ports for 5 PCs (VLAN 40)
interface range FastEthernet0/1-5
 switchport mode access
 switchport access vlan 40
 exit

! Access port for AP2 (WiFi, VLAN 50)
interface FastEthernet0/6
 switchport mode access
 switchport access vlan 50
 exit

end
write memory
```

---

## Step 4.5 – Configure SW-Library (NEW)

Click **SW-Library** → **CLI tab**:

```
enable
configure terminal
hostname SW-Library

vlan 60
 name Library
exit

! Trunk to SW-DIST
interface GigabitEthernet0/1
 switchport mode trunk
 switchport trunk allowed vlan 60
 exit

! Access ports for 5 PCs
interface range FastEthernet0/1-5
 switchport mode access
 switchport access vlan 60
 exit

! Access port for AP3 (WiFi)
interface FastEthernet0/6
 switchport mode access
 switchport access vlan 60
 exit

end
write memory
```

---

## Step 4.6 – Configure SW-IT (NEW)

Click **SW-IT** → **CLI tab**:

```
enable
configure terminal
hostname SW-IT

vlan 70
 name IT-Dept
exit

! Trunk to SW-DIST
interface GigabitEthernet0/1
 switchport mode trunk
 switchport trunk allowed vlan 70
 exit

! Access ports for 5 PCs
interface range FastEthernet0/1-5
 switchport mode access
 switchport access vlan 70
 exit

end
write memory
```

---

## Step 4.7 – Configure SW-Mgmt (NEW)

Click **SW-Mgmt** → **CLI tab**:

```
enable
configure terminal
hostname SW-Mgmt

vlan 80
 name Management
exit

! Trunk to SW-DIST
interface GigabitEthernet0/1
 switchport mode trunk
 switchport trunk allowed vlan 80
 exit

! Access ports for 3 PCs
interface range FastEthernet0/1-3
 switchport mode access
 switchport access vlan 80
 exit

end
write memory
```

---

> ✅ All switches configured. Save file (Ctrl+S).

---

---

# ══ PHASE 5: CONFIGURE THE ROUTER (R1) ══

## How to Open CLI on Router

1. **Click** on **R1**
2. Go to **CLI** tab
3. If prompted: `Continue with configuration dialog? [yes/no]:` → type `no`
4. Press **Enter** to get `Router>` prompt

---

## Step 5.1 – Basic Router Setup

```
enable
configure terminal
hostname R1
no ip domain-lookup
```

---

## Step 5.2 – Configure Physical Interfaces (No IP)

```
interface GigabitEthernet0/0
 no ip address
 no shutdown
 exit

interface GigabitEthernet0/1
 ip address dhcp
 ip nat outside
 no shutdown
 exit
```

---

## Step 5.3 – Configure Sub-Interfaces (Router-on-a-Stick) – VLAN 10 & 20

```
! VLAN 10 (Admin)
interface GigabitEthernet0/0.10
 encapsulation dot1Q 10
 ip address 192.168.10.1 255.255.255.0
 ip nat inside
 ip access-group ADMIN-PROTECT in
 no shutdown
 exit

! VLAN 20 (Faculty)
interface GigabitEthernet0/0.20
 encapsulation dot1Q 20
 ip address 192.168.20.1 255.255.255.0
 ip nat inside
 no shutdown
 exit
```

---

## Step 5.4 – Configure Sub-Interfaces – VLAN 30, 40, 50

```
! VLAN 30 (Lab/Students)
interface GigabitEthernet0/0.30
 encapsulation dot1Q 30
 ip address 192.168.30.1 255.255.255.0
 ip nat inside
 ip access-group LAB-RESTRICT in
 no shutdown
 exit

! VLAN 40 (Hostel wired)
interface GigabitEthernet0/0.40
 encapsulation dot1Q 40
 ip address 192.168.40.1 255.255.255.0
 ip nat inside
 ip access-group HOSTEL-RESTRICT in
 no shutdown
 exit

! VLAN 50 (Hostel WiFi)
interface GigabitEthernet0/0.50
 encapsulation dot1Q 50
 ip address 192.168.50.1 255.255.255.0
 ip nat inside
 no shutdown
 exit
```

---

## Step 5.5 – Configure Sub-Interfaces – NEW VLANs (60, 70, 80, 90)

```
! VLAN 60 (Library)
interface GigabitEthernet0/0.60
 encapsulation dot1Q 60
 ip address 192.168.60.1 255.255.255.0
 ip nat inside
 no shutdown
 exit

! VLAN 70 (IT Dept)
interface GigabitEthernet0/0.70
 encapsulation dot1Q 70
 ip address 192.168.70.1 255.255.255.0
 ip nat inside
 no shutdown
 exit

! VLAN 80 (Management)
interface GigabitEthernet0/0.80
 encapsulation dot1Q 80
 ip address 192.168.80.1 255.255.255.0
 ip nat inside
 no shutdown
 exit

! VLAN 90 (Guest WiFi – Isolated)
interface GigabitEthernet0/0.90
 encapsulation dot1Q 90
 ip address 192.168.90.1 255.255.255.0
 ip nat inside
 ip access-group GUEST-ISOLATE in
 no shutdown
 exit
```

---

## Step 5.6 – Configure DHCP Pools (for all 9 VLANs)

```
! Exclude gateway IPs from DHCP
ip dhcp excluded-address 192.168.10.1 192.168.10.10
ip dhcp excluded-address 192.168.20.1 192.168.20.10
ip dhcp excluded-address 192.168.30.1 192.168.30.10
ip dhcp excluded-address 192.168.40.1 192.168.40.10
ip dhcp excluded-address 192.168.50.1 192.168.50.10
ip dhcp excluded-address 192.168.60.1 192.168.60.10
ip dhcp excluded-address 192.168.70.1 192.168.70.10
ip dhcp excluded-address 192.168.80.1 192.168.80.10
ip dhcp excluded-address 192.168.90.1 192.168.90.10

! ADMIN Pool (VLAN 10)
ip dhcp pool ADMIN
 network 192.168.10.0 255.255.255.0
 default-router 192.168.10.1
 dns-server 192.168.10.100
 exit

! FACULTY Pool (VLAN 20)
ip dhcp pool FACULTY
 network 192.168.20.0 255.255.255.0
 default-router 192.168.20.1
 dns-server 192.168.10.100
 exit

! LAB Pool (VLAN 30)
ip dhcp pool LAB
 network 192.168.30.0 255.255.255.0
 default-router 192.168.30.1
 dns-server 192.168.10.100
 exit

! HOSTEL Pool (VLAN 40)
ip dhcp pool HOSTEL
 network 192.168.40.0 255.255.255.0
 default-router 192.168.40.1
 dns-server 192.168.10.100
 exit

! HOSTEL-WIFI Pool (VLAN 50)
ip dhcp pool HOSTEL-WIFI
 network 192.168.50.0 255.255.255.0
 default-router 192.168.50.1
 dns-server 192.168.10.100
 exit

! LIBRARY Pool (VLAN 60)
ip dhcp pool LIBRARY
 network 192.168.60.0 255.255.255.0
 default-router 192.168.60.1
 dns-server 192.168.10.100
 exit

! IT-DEPT Pool (VLAN 70)
ip dhcp pool IT-DEPT
 network 192.168.70.0 255.255.255.0
 default-router 192.168.70.1
 dns-server 192.168.10.100
 exit

! MANAGEMENT Pool (VLAN 80)
ip dhcp pool MANAGEMENT
 network 192.168.80.0 255.255.255.0
 default-router 192.168.80.1
 dns-server 192.168.10.100
 exit

! GUEST Pool (VLAN 90) – Uses public DNS
ip dhcp pool GUEST
 network 192.168.90.0 255.255.255.0
 default-router 192.168.90.1
 dns-server 8.8.8.8
 exit
```

---

## Step 5.7 – Configure Security ACLs

```
! Block Lab (VLAN 30) from Admin (VLAN 10)
ip access-list extended LAB-RESTRICT
 deny ip 192.168.30.0 0.0.0.255 192.168.10.0 0.0.0.255
 permit ip any any
 exit

! Block Hostel (VLAN 40) from Admin (VLAN 10)
ip access-list extended HOSTEL-RESTRICT
 deny ip 192.168.40.0 0.0.0.255 192.168.10.0 0.0.0.255
 permit ip any any
 exit

! Block Admin-Protect (applied to VLAN 10)
ip access-list extended ADMIN-PROTECT
 deny ip 192.168.30.0 0.0.0.255 192.168.10.0 0.0.0.255
 deny ip 192.168.40.0 0.0.0.255 192.168.10.0 0.0.0.255
 deny ip 192.168.90.0 0.0.0.255 192.168.10.0 0.0.0.255
 permit ip any any
 exit

! Isolate Guest (VLAN 90) from all internal networks
ip access-list extended GUEST-ISOLATE
 deny ip 192.168.90.0 0.0.0.255 192.168.0.0 0.0.255.255
 permit ip 192.168.90.0 0.0.0.255 any
 exit
```

---

## Step 5.8 – Configure NAT (Internet Access)

```
! NAT configuration
access-list 1 permit 192.168.0.0 0.0.255.255
ip nat inside source list 1 interface GigabitEthernet0/1 overload
```

---

## Step 5.9 – Configure Security (Passwords)

```
! Enable password
enable secret lsl@admin2026

! Encrypt all passwords
service password-encryption

! Console line password
line console 0
 password console123
 login
 exit

! VTY (Telnet/SSH) password
line vty 0 4
 password remote123
 login
 exit

! Banner MOTD
banner motd #
*** LSL University Smart College Network ***
*** Authorized Access Only                ***
*** Expanded Infrastructure (52 Devices) ***
#
```

---

## Step 5.10 – Save Router Configuration

```
end
write memory
```

> ✅ You should see: `Building configuration... [OK]`

---

> 💾 **Save your file** (Ctrl+S)

---

---

# ══ PHASE 6: CONFIGURE THE SERVERS ══

## Step 6.1 – Configure SRV1 (DNS & HTTP Server)

1. Click **SRV1**
2. Go to **Desktop** tab
3. Click **IP Configuration**
4. Select **Static**
5. Enter:
   - **IP Address:** `192.168.10.100`
   - **Subnet Mask:** `255.255.255.0`
   - **Default Gateway:** `192.168.10.1`
   - **DNS Server:** `192.168.10.100`
6. Click **Close**

### Enable DNS Service on SRV1

1. Still in **SRV1 → Services** tab
2. Click **DNS** in the left menu
3. Make sure it says **On**
4. Add a DNS record:
   - **Name:** `lsl.edu`
   - **Address:** `192.168.10.100`
   - Click **Add**

### Enable HTTP Service on SRV1

1. Still in **Services** tab
2. Click **HTTP**
3. Make sure it's **On**
4. Click on `index.html` and edit to:
   ```html
   <html><body><h1>Welcome to LSL University!</h1>
   <p>Expanded Smart College Network - 52 Devices</p>
   </body></html>
   ```
5. Click **Save**

---

## Step 6.2 – Configure SRV2 (FTP Server)

1. Click **SRV2**
2. Go to **Desktop** tab
3. Click **IP Configuration**
4. Select **Static**
5. Enter:
   - **IP Address:** `192.168.10.101`
   - **Subnet Mask:** `255.255.255.0`
   - **Default Gateway:** `192.168.10.1`
   - **DNS Server:** `192.168.10.100`
6. Click **Close**

### Enable FTP Service on SRV2

1. Go to **Services** tab
2. Click **FTP**
3. Make sure it's **On**
4. (FTP is ready to use)

---

---

# ══ PHASE 7: CONFIGURE WIRELESS ACCESS POINTS ══

## Step 7.1 – Configure AP1 (Students WiFi – VLAN 30)

1. Click **AP1**
2. Go to **Config** tab
3. Click **Wireless** in the left menu
4. Set:
   - **SSID:** `LSL_Students`
   - **Authentication:** WPA2-PSK
   - **Passphrase:** `LSLstudent2026`
   - **Default Gateway:** `192.168.30.1`
   - **IP Address:** (leave auto-configured or set to `192.168.30.254`)
5. Click **OK**

---

## Step 7.2 – Configure AP2 (Hostel WiFi – VLAN 50)

1. Click **AP2**
2. Go to **Config** tab
3. Click **Wireless**
4. Set:
   - **SSID:** `LSL_Hostel`
   - **Authentication:** WPA2-PSK
   - **Passphrase:** `LSLhostel2026`
   - **Default Gateway:** `192.168.50.1`
   - **IP Address:** (auto or `192.168.50.254`)
5. Click **OK**

---

## Step 7.3 – Configure AP3 (Library WiFi – VLAN 60)

1. Click **AP3**
2. Go to **Config** tab
3. Click **Wireless**
4. Set:
   - **SSID:** `LSL_Library`
   - **Authentication:** WPA2-PSK
   - **Passphrase:** `LSLlibrary2026`
   - **Default Gateway:** `192.168.60.1`
5. Click **OK**

---

## Step 7.4 – Configure AP4 (Guest WiFi – VLAN 90 – Isolated)

1. Click **AP4**
2. Go to **Config** tab
3. Click **Wireless**
4. Set:
   - **SSID:** `LSL_Guest`
   - **Authentication:** WPA2-PSK
   - **Passphrase:** `LSLguest2026`
   - **Default Gateway:** `192.168.90.1`
5. Click **OK**

> ⚠️ **Note:** AP4 is isolated and cannot access internal networks (VLAN 10-80) due to GUEST-ISOLATE ACL

---

## Step 7.5 – Configure Wireless Laptops

For **each wireless laptop** (Laptop1, Laptop2, Laptop3):

1. Click the **laptop**
2. Go to **Physical** tab
3. Click **Power Off**
4. **Remove** the **Ethernet NIC** (drag it to trash or right-click delete)
5. **Add** a **WPC300N wireless NIC**:
   - Click **Add** → Find **WPC300N** → Click **Install**
6. Click **Power On**

### Connect Laptops to WiFi

For **Laptop1 & Laptop2** (connect to AP1 – Students):
1. Click the laptop
2. Go to **Desktop** tab
3. Click **Wireless Network** (or adapter icon)
4. Select SSID: `LSL_Students`
5. Enter passphrase: `LSLstudent2026`
6. Click **Connect**

For **Laptop3** (connect to AP2 – Hostel):
1. Click the laptop
2. Go to **Desktop** tab
3. Click **Wireless Network**
4. Select SSID: `LSL_Hostel`
5. Enter passphrase: `LSLhostel2026`
6. Click **Connect**

---

---

# ══ PHASE 8: CONFIGURE PC IP ADDRESSES (DHCP) ══

For **each of the 31 PCs**, do the following:

1. **Click** on the PC
2. Go to **Desktop** tab
3. Click **IP Configuration**
4. Select **DHCP** radio button
5. Wait 5-10 seconds

> The PC should auto-receive an IP like:
> - Admin PCs → 192.168.10.11, 192.168.10.12, etc.
> - Faculty PCs → 192.168.20.11, 192.168.20.12, etc.
> - Lab PCs → 192.168.30.11, 192.168.30.12, etc.
> - Hostel PCs → 192.168.40.11, 192.168.40.12, etc.
> - Library PCs → 192.168.60.11, 192.168.60.12, etc.
> - IT PCs → 192.168.70.11, 192.168.70.12, etc.
> - Mgmt PCs → 192.168.80.11, 192.168.80.12, etc.

---

### If DHCP Doesn't Work – Manual IP Reference Table

| Device | IP | Subnet | GW | DNS |
|--------|----|----|----|----|
| Admin-PC1–5 | 192.168.10.11–15 | 255.255.255.0 | 192.168.10.1 | 192.168.10.100 |
| Faculty-PC1–5 | 192.168.20.11–15 | 255.255.255.0 | 192.168.20.1 | 192.168.10.100 |
| Lab-PC1–5 | 192.168.30.11–15 | 255.255.255.0 | 192.168.30.1 | 192.168.10.100 |
| Hostel-PC1–5 | 192.168.40.11–15 | 255.255.255.0 | 192.168.40.1 | 192.168.10.100 |
| Library-PC1–5 | 192.168.60.11–15 | 255.255.255.0 | 192.168.60.1 | 192.168.10.100 |
| IT-PC1–5 | 192.168.70.11–15 | 255.255.255.0 | 192.168.70.1 | 192.168.10.100 |
| Mgmt-PC1–3 | 192.168.80.11–13 | 255.255.255.0 | 192.168.80.1 | 192.168.10.100 |

---

---

# ══ PHASE 9: TEST THE NETWORK ══

## How to Use Ping

1. Click on a PC
2. Go to **Desktop** tab
3. Click **Command Prompt**
4. Type: `ping <IP>`

---

## Test 1 – Inter-VLAN Routing (Admin ↔ Faculty)

1. Click **Admin-PC1** → Desktop → Command Prompt
2. Type: `ping 192.168.20.11`
3. **Expected result: `Reply from 192.168.20.11`** ✅

---

## Test 2 – Inter-VLAN Routing (Admin ↔ Library)

1. Click **Admin-PC1** → Desktop → Command Prompt
2. Type: `ping 192.168.60.11`
3. **Expected result: `Reply from 192.168.60.11`** ✅

---

## Test 3 – ACL Blocking (Lab → Admin BLOCKED)

1. Click **Lab-PC1** → Desktop → Command Prompt
2. Type: `ping 192.168.10.11`
3. **Expected result: `Request timeout` or `Destination host unreachable`** ✅ (Should FAIL)

---

## Test 4 – ACL Blocking (Hostel → Admin BLOCKED)

1. Click **Hostel-PC1** → Desktop → Command Prompt
2. Type: `ping 192.168.10.11`
3. **Expected result: `Request timeout`** ✅ (Should FAIL)

---

## Test 5 – ACL Blocking (Guest WiFi → Admin BLOCKED)

1. Connect a laptop to AP4 Guest WiFi (if available in Packet Tracer)
2. Type: `ping 192.168.10.11`
3. **Expected result: `Request timeout`** ✅ (Should FAIL – Guest isolated)

---

## Test 6 – Inter-VLAN Permitted (Faculty ↔ Hostel)

1. Click **Faculty-PC1** → Desktop → Command Prompt
2. Type: `ping 192.168.40.11`
3. **Expected result: `Reply from 192.168.40.11`** ✅

---

## Test 7 – IT ↔ Faculty (Different Dept, Allowed)

1. Click **IT-PC1** → Desktop → Command Prompt
2. Type: `ping 192.168.20.11`
3. **Expected result: `Reply from 192.168.20.11`** ✅

---

## Test 8 – Management Can Reach Admin

1. Click **Mgmt-PC1** → Desktop → Command Prompt
2. Type: `ping 192.168.10.11`
3. **Expected result: `Reply from 192.168.10.11`** ✅

---

## Test 9 – Server Ping (Any PC → SRV1)

1. Click **Faculty-PC1** → Desktop → Command Prompt
2. Type: `ping 192.168.10.100`
3. **Expected result: `Reply from 192.168.10.100`** ✅

---

## Test 10 – FTP Server Ping (Any PC → SRV2)

1. Click **Admin-PC1** → Desktop → Command Prompt
2. Type: `ping 192.168.10.101`
3. **Expected result: `Reply from 192.168.10.101`** ✅

---

## Test 11 – DHCP Check (ipconfig)

1. Click any PC → Desktop → Command Prompt
2. Type: `ipconfig`
3. **Expected result:** Shows auto-assigned IP in correct subnet ✅

---

## Test 12 – Web Browser Test

1. Click **Admin-PC1** → Desktop → **Web Browser**
2. Type in URL bar: `http://192.168.10.100`
3. **Expected result:** "Welcome to LSL University!" page loads ✅

---

## Test 13 – Wireless Connectivity (Laptop1 → Lab-PC1)

1. Ensure Laptop1 is connected to AP1 (LSL_Students, VLAN 30)
2. Click **Laptop1** → Desktop → Command Prompt
3. Type: `ping 192.168.30.11`
4. **Expected result: `Reply from 192.168.30.11`** ✅

---

## Test 14 – Wireless Isolation (Laptop on AP4 Guest → Admin)

1. If AP4 is connected and a wireless client is on Guest VLAN 90:
2. Type: `ping 192.168.10.11`
3. **Expected result: `Request timeout`** ✅ (Guest is isolated)

---

> 📸 **TAKE SCREENSHOTS of every test!** You need these for your report.

---

---

# ══ PHASE 10: VERIFY CONFIGURATIONS ══

Click on **R1** → **CLI** tab and run these commands:

### Verify All Interfaces are Up

```
show ip interface brief
```

> **Expected:** All Gi0/0, Gi0/0.10, Gi0/0.20, ... Gi0/0.90, Gi0/1 show `up/up`

---

### Verify DHCP Bindings

```
show ip dhcp binding
```

> **Expected:** All PCs listed with assigned IPs (192.168.10.11 through 192.168.90.x)

---

### Verify NAT Translations (if devices access Cloud)

```
show ip nat translations
```

---

### View Full Running Config

```
show running-config
```

> **Take a screenshot** of this for your report (shows all VLAN sub-interfaces, DHCP pools, ACLs)

---

### Verify VLANs on Each Switch

On **SW-DIST**:
```
show vlan brief
```

> **Expected:** VLANs 10, 20, 30, 40, 50, 60, 70, 80, 90 all active

---

Repeat on **each access switch** (SW-Admin, SW-Faculty, etc.):
```
show vlan brief
```

---

---

# ══ PHASE 11: COMMON PROBLEMS & FIXES ══

| Problem | Cause | Fix |
|---------|-------|-----|
| Links stay orange/red | STP convergence or wrong cable | Wait 30 sec, or verify cable is Straight-Through (not Crossover) |
| PC can't ping gateway | PC VLAN or IP misconfigured | Check PC's switch access port is set to correct VLAN |
| DHCP not assigning IPs | Trunk port not configured on switch | Verify `switchport mode trunk` on switch Gi0/1 |
| Inter-VLAN ping fails | Router sub-interface not up | Check `show ip interface brief` on R1 |
| ACL not blocking expected traffic | ACL not applied to interface | Verify `ip access-group` commands on router |
| Can't access web server | HTTP service off or DNS not configured | Check SRV1 → Services → HTTP is ON |
| AP not broadcasting SSID | AP not powered on or misconfigured | Click AP → Config → Wireless → verify SSID and passphrase |
| Wireless laptop can't connect | Wrong passphrase or SSID not in range | Verify passphrase matches, check laptop is near AP |
| Guest WiFi can access internal | GUEST-ISOLATE ACL not applied | Verify ACL applied to Gi0/0.90 on R1 |
| "% Invalid input" error in CLI | Wrong configuration mode | Type `enable` then `configure terminal` |

---

---

# ══ FINAL CHECKLIST ══

Before submitting, verify each item:

### Infrastructure
- [ ] **R1 router placed** (Cisco 2911) connected to Cloud
- [ ] **SW-DIST placed** (Cisco 2960) – distribution hub
- [ ] **7 access switches placed** (SW-Admin, SW-Faculty, SW-Lab, SW-Hostel, SW-Library, SW-IT, SW-Mgmt)
- [ ] **All switches connected** to SW-DIST via trunk ports
- [ ] **Cloud connected** to R1 Gi0/1

### Servers
- [ ] **SRV1 placed** with IP 192.168.10.100, DNS ON, HTTP ON
- [ ] **SRV2 placed** with IP 192.168.10.101, FTP ON

### End Devices
- [ ] **31 PCs placed** (5 + 5 + 5 + 5 + 5 + 5 + 3 per departments)
- [ ] **All PCs cabled** to their respective switches
- [ ] **4 APs placed** (AP1, AP2, AP3, AP4)
- [ ] **3 Wireless laptops configured** with WPC300N NIC

### Switch Configurations
- [ ] **SW-DIST configured** with all 9 VLANs and trunk ports
- [ ] **SW-Admin** (VLAN 10, trunk to SW-DIST, 5 access ports)
- [ ] **SW-Faculty** (VLAN 20, trunk to SW-DIST, 5 access ports)
- [ ] **SW-Lab** (VLAN 30, trunk to SW-DIST, 5 access ports + AP1)
- [ ] **SW-Hostel** (VLAN 40/50, trunk to SW-DIST, 5 access ports + AP2)
- [ ] **SW-Library** (VLAN 60, trunk to SW-DIST, 5 access ports + AP3)
- [ ] **SW-IT** (VLAN 70, trunk to SW-DIST, 5 access ports)
- [ ] **SW-Mgmt** (VLAN 80, trunk to SW-DIST, 3 access ports)

### Router Configuration
- [ ] **Router sub-interfaces created** for all 9 VLANs (Gi0/0.10–.90)
- [ ] **DHCP pools configured** for all 9 departments
- [ ] **ACL rules** blocking Lab→Admin, Hostel→Admin, Guest→Internal
- [ ] **NAT configured** for internet access (Gi0/1)
- [ ] **Router passwords set** (enable secret, console, VTY)
- [ ] **Banner MOTD configured**

### Wireless Configuration
- [ ] **AP1 configured** (LSL_Students, VLAN 30, WPA2-PSK)
- [ ] **AP2 configured** (LSL_Hostel, VLAN 50, WPA2-PSK)
- [ ] **AP3 configured** (LSL_Library, VLAN 60, WPA2-PSK)
- [ ] **AP4 configured** (LSL_Guest, VLAN 90, WPA2-PSK, isolated)
- [ ] **3 Laptops connected** to WiFi with correct SSID/passphrase

### Server Configuration
- [ ] **SRV1 DNS record** (`lsl.edu` → 192.168.10.100)
- [ ] **SRV1 HTTP welcome page** configured
- [ ] **SRV2 FTP enabled**

### PC Configuration
- [ ] **All 31 PCs set to DHCP**
- [ ] **PCs receive correct IPs** from their VLAN's DHCP pool

### Testing
- [ ] **DHCP working** – PCs auto-assigned IPs ✅
- [ ] **Inter-VLAN routing** – Admin ↔ Faculty ✅
- [ ] **Inter-VLAN routing** – Admin ↔ Library ✅
- [ ] **ACL blocking** – Lab → Admin ❌ (blocked) ✅
- [ ] **ACL blocking** – Hostel → Admin ❌ (blocked) ✅
- [ ] **ACL blocking** – Guest → Internal ❌ (blocked) ✅
- [ ] **Server reachable** – `ping 192.168.10.100` ✅
- [ ] **FTP server reachable** – `ping 192.168.10.101` ✅
- [ ] **Web browser** – `http://192.168.10.100` ✅
- [ ] **Wireless connectivity** – Laptop1 ping Lab-PC1 ✅
- [ ] **All interfaces up** – `show ip interface brief` ✅
- [ ] **VLANs active** – `show vlan brief` on all switches ✅
- [ ] **Screenshots taken** of all test results

---

---

# ══ VIVA CHEAT SHEET ══

| Question | Answer |
|----------|--------|
| **What is VLAN?** | Virtual LAN – logically segments a network into isolated broadcast domains without separate physical switches |
| **What is Router-on-a-Stick?** | Technique where a single router interface handles multiple VLANs using sub-interfaces with 802.1Q trunk encapsulation |
| **What is a trunk port?** | Switch port carrying traffic for multiple VLANs using 802.1Q tagging |
| **What is DHCP?** | Dynamic Host Configuration Protocol – automatically assigns IP, subnet, gateway, DNS to devices |
| **What is ACL?** | Access Control List – filters network traffic based on permit/deny rules on router interfaces |
| **What is NAT?** | Network Address Translation – translates private IPs to public IP for internet communication |
| **Why hierarchical topology?** | Provides scalability, easy management, redundancy with Core/Distribution/Access layers |
| **What is dot1Q?** | IEEE 802.1Q – VLAN tagging standard adding 4-byte tag to identify VLAN membership |
| **Why subnetting?** | Divides large networks into manageable segments, reduces broadcast, improves security/performance |
| **Admin VLAN gateway?** | 192.168.10.1 |
| **Faculty VLAN gateway?** | 192.168.20.1 |
| **Lab VLAN gateway?** | 192.168.30.1 |
| **Hostel VLAN gateway?** | 192.168.40.1 |
| **Library VLAN gateway?** | 192.168.60.1 |
| **IT VLAN gateway?** | 192.168.70.1 |
| **Management VLAN gateway?** | 192.168.80.1 |
| **Guest VLAN gateway?** | 192.168.90.1 (isolated) |
| **What does ACL block?** | Lab (30), Hostel (40), Guest (90) from accessing Admin (10) |
| **What is VLAN 50?** | Hostel WiFi network (separate from wired Hostel VLAN 40) |
| **How many devices total?** | 52 devices (10 infrastructure, 2 servers, 31 PCs, 4 APs, 3 laptops) |
| **How many VLANs?** | 9 VLANs (10, 20, 30, 40, 50, 60, 70, 80, 90) |
| **What is SW-DIST?** | Distribution switch – aggregates all 7 access switches, trunks to R1 |
| **Why 3 laptops not 4?** | Laptop3 is on Hostel WiFi (VLAN 50); Laptop1–2 on Students WiFi (VLAN 30) |

---

---

# ══ SUBMISSION DELIVERABLES ══

For your final report, include:

1. **Title Page** – Name, USN, Course, Semester, Instructor
2. **Network Diagram** – Screenshot of full topology from Packet Tracer
3. **Device List** – 52 devices with models, IPs, VLANs
4. **VLAN Table** – All 9 VLANs with subnets, gateways, purposes
5. **IP Addressing Table** – All 52 devices with assigned IPs
6. **Configuration Files** – CLI commands from all devices
7. **Test Results** – Screenshots of all 14 tests (ping, DHCP, web, etc.)
8. **Verification Commands** – Output of `show` commands from R1 and switches
9. **Security Analysis** – Explanation of ACLs and their effectiveness
10. **Scalability Discussion** – How this network can grow further
11. **Conclusion** – Summary of implementation and lessons learned

---

*LSL University – Computer Networks IA3 | Smart College Network (Expanded Infrastructure)*  
*Total Devices: 52 | Total VLANs: 9 | Network: 192.168.0.0/16*

---
