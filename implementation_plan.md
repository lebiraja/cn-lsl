# 📡 CN IA3 – Smart College Network (Cisco Packet Tracer)
## Complete Implementation Plan for LSL University

---

## 📋 Project Summary

**Course:** Computer Networks (23DC2008) | **Semester:** VI  
**Instructor:** Mr. Rahul R  
**Total Marks:** 30 (Project) + 10 (Online Certification) = **40 Marks**  
**Tool:** Cisco Packet Tracer  

---

## 🎯 Rubric Criteria Mapping (How to Score 30/30)

The project is graded on **6 rubric criteria**, each worth **5 marks**:

| # | Rubric Criteria | What Gets You 5/5 | Your Plan Covers It? |
|---|---|---|---|
| 1 | **Problem Definition & Requirement Analysis** | Clear org scenario, detailed requirements (users, departments, services) | ✅ INFO.md Section 1-3 |
| 2 | **Network Design & Architecture** | Well-structured logical & physical design, optimal topology, proper subnetting | ✅ INFO.md Section 5-8 |
| 3 | **Implementation & Configuration** | Complete & correct config (VLANs, routing, services) with no errors | ✅ GUIDE.md Phases 1-6 |
| 4 | **Security & Network Optimization** | Strong security (ACL, firewall, segmentation) + performance optimization | ✅ GUIDE.md Phase 7 |
| 5 | **Documentation & Presentation** | Clear report, professional diagrams, excellent explanation & demo | ✅ GUIDE.md Phase 10 |
| 6 | **Scalability & Real-World Feasibility** | Highly scalable design with real-world applicability | ✅ INFO.md Section 13 |

---

## 🏗️ Step-by-Step Packet Tracer Implementation

### STEP 1: Place All Devices on the Canvas

Open Cisco Packet Tracer and place these devices:

| Device | Model | Quantity | Purpose |
|--------|-------|----------|---------|
| Router | 2911 | 1 | Core routing, Inter-VLAN, DHCP, NAT |
| Switch | 2960 | 4 | Admin, Academic, Lab, Hostel |
| Server | Generic Server | 1 | DHCP/DNS/Web/File services |
| PC | Generic PC | 10 | Admin department (2-3 per switch demo) |
| PC | Generic PC | 10 | Faculty |
| PC | Generic PC | 10 | Students |
| PC | Generic PC | 10 | Labs |
| Access Point | WRT300N or Generic AP | 2 | Students WiFi + Hostel WiFi |
| Cloud | Internet Cloud | 1 | Simulates ISP/Internet |

> [!TIP]
> You don't need all 180 devices. Place **2-3 PCs per VLAN** to demonstrate. The simulation proves the concept.

**Layout suggestion:**
```
                    [Cloud/Internet]
                         |
                    [Router 2911]
                    /    |    \     \
            [SW-Admin] [SW-Academic] [SW-Lab] [SW-Hostel]
              |  |       |  |         |  |      |    |
            PC  PC     PC  PC       PC  PC    AP1   AP2
                       (Faculty)              |      |
                                           Laptop  Laptop
```

---

### STEP 2: Cable Everything

| Connection | Cable Type |
|-----------|-----------|
| PC → Switch | Copper Straight-Through |
| Switch → Router | Copper Straight-Through |
| Switch → Switch (if cascading) | Crossover |
| Router → Cloud | Copper Straight-Through |
| Server → Switch (Admin) | Copper Straight-Through |

**Specific port assignments:**
- Router `GigabitEthernet0/0` → SW-Admin (trunk to all switches)
- Router `GigabitEthernet0/1` → Cloud (Internet)
- Server → SW-Admin `Fa0/24`

---

### STEP 3: Configure VLANs on ALL 4 Switches

Run on **each switch**:

```
enable
configure terminal

vlan 10
 name ADMIN
vlan 20
 name FACULTY
vlan 30
 name STUDENTS
vlan 40
 name LABS
vlan 50
 name HOSTEL
exit
```

**Assign ports to VLANs (example for SW-Admin):**

```
interface range fa0/1-5
 switchport mode access
 switchport access vlan 10

interface fa0/24
 switchport mode access
 switchport access vlan 10
```

**For SW-Academic (Faculty + Students):**
```
interface range fa0/1-5
 switchport mode access
 switchport access vlan 20

interface range fa0/6-10
 switchport mode access
 switchport access vlan 30
```

**For SW-Lab:**
```
interface range fa0/1-10
 switchport mode access
 switchport access vlan 40
```

**For SW-Hostel:**
```
interface range fa0/1-5
 switchport mode access
 switchport access vlan 50
```

**Set trunk port on each switch (the port connecting to router):**
```
interface gig0/1
 switchport mode trunk
 switchport trunk allowed vlan 10,20,30,40,50
```

---

### STEP 4: Configure Inter-VLAN Routing (Router-on-a-Stick)

On the **Router 2911**:

```
enable
configure terminal
hostname LSL-CORE-ROUTER

interface GigabitEthernet0/0
 no shutdown

interface GigabitEthernet0/0.10
 encapsulation dot1Q 10
 ip address 192.168.10.1 255.255.255.0

interface GigabitEthernet0/0.20
 encapsulation dot1Q 20
 ip address 192.168.20.1 255.255.255.0

interface GigabitEthernet0/0.30
 encapsulation dot1Q 30
 ip address 192.168.30.1 255.255.255.0

interface GigabitEthernet0/0.40
 encapsulation dot1Q 40
 ip address 192.168.40.1 255.255.255.0

interface GigabitEthernet0/0.50
 encapsulation dot1Q 50
 ip address 192.168.50.1 255.255.255.0

exit
```

---

### STEP 5: Configure DHCP on Router

```
ip dhcp excluded-address 192.168.10.1 192.168.10.10
ip dhcp excluded-address 192.168.20.1 192.168.20.10
ip dhcp excluded-address 192.168.30.1 192.168.30.10
ip dhcp excluded-address 192.168.40.1 192.168.40.10
ip dhcp excluded-address 192.168.50.1 192.168.50.10

ip dhcp pool ADMIN
 network 192.168.10.0 255.255.255.0
 default-router 192.168.10.1
 dns-server 192.168.10.100

ip dhcp pool FACULTY
 network 192.168.20.0 255.255.255.0
 default-router 192.168.20.1
 dns-server 192.168.10.100

ip dhcp pool STUDENTS
 network 192.168.30.0 255.255.255.0
 default-router 192.168.30.1
 dns-server 192.168.10.100

ip dhcp pool LABS
 network 192.168.40.0 255.255.255.0
 default-router 192.168.40.1
 dns-server 192.168.10.100

ip dhcp pool HOSTEL
 network 192.168.50.0 255.255.255.0
 default-router 192.168.50.1
 dns-server 192.168.10.100
```

> [!IMPORTANT]
> After configuring DHCP, set all PCs to **DHCP mode** (Desktop → IP Configuration → DHCP). They should auto-receive IPs.

---

### STEP 6: Configure the Server

Set the server's IP **statically**:
- **IP:** 192.168.10.100
- **Subnet:** 255.255.255.0
- **Gateway:** 192.168.10.1

**Enable these services on the server:**

| Service | Configuration |
|---------|--------------|
| **DNS** | Add A record: `lsl.edu` → `192.168.10.100` |
| **HTTP** | Turn ON, edit `index.html` with "Welcome to LSL University" |
| **DHCP** | Can be OFF (router handles it) |

---

### STEP 7: Configure NAT (Internet Access)

On the **Router**:

```
interface GigabitEthernet0/1
 ip address dhcp
 ip nat outside
 no shutdown

interface GigabitEthernet0/0.10
 ip nat inside
interface GigabitEthernet0/0.20
 ip nat inside
interface GigabitEthernet0/0.30
 ip nat inside
interface GigabitEthernet0/0.40
 ip nat inside
interface GigabitEthernet0/0.50
 ip nat inside

access-list 1 permit 192.168.0.0 0.0.255.255
ip nat inside source list 1 interface GigabitEthernet0/1 overload
```

---

### STEP 8: Configure Security (ACL) ⚠️ CRITICAL FOR MARKS

**Rule 1: Block Students (VLAN 30) from accessing Admin (VLAN 10):**

```
access-list 100 deny ip 192.168.30.0 0.0.0.255 192.168.10.0 0.0.0.255
access-list 100 permit ip any any

interface GigabitEthernet0/0.30
 ip access-group 100 in
```

**Rule 2: Block Hostel (VLAN 50) from accessing Admin (VLAN 10):**

```
access-list 101 deny ip 192.168.50.0 0.0.0.255 192.168.10.0 0.0.0.255
access-list 101 permit ip any any

interface GigabitEthernet0/0.50
 ip access-group 101 in
```

**Rule 3: Password protect the router:**

```
enable secret lsl@admin2026
line console 0
 password console123
 login
line vty 0 4
 password remote123
 login
```

**Rule 4: Port Security on switches (bonus):**

```
interface fa0/1
 switchport port-security
 switchport port-security maximum 1
 switchport port-security violation shutdown
```

---

### STEP 9: Configure Wireless Access Points

1. Click on **Access Point 1**
2. Go to **Config** tab → **Wireless**
3. Set:
   - SSID: `LSL_Students`
   - Authentication: WPA2-PSK
   - Passphrase: `LSLstudent2026`

4. Repeat for **Access Point 2**:
   - SSID: `LSL_Hostel`
   - Authentication: WPA2-PSK
   - Passphrase: `LSLhostel2026`

5. On wireless laptops: remove Ethernet module, add **WPC300N** wireless module
6. Connect to respective SSID

---

### STEP 10: Testing & Verification

Run these tests and **screenshot everything**:

| Test | Command | Expected Result |
|------|---------|----------------|
| Admin PC → Faculty PC | `ping 192.168.20.X` | ✅ Success |
| Student PC → Lab PC | `ping 192.168.40.X` | ✅ Success |
| Student PC → Admin PC | `ping 192.168.10.X` | ❌ Blocked by ACL |
| Any PC → Internet | `ping 8.8.8.8` | ✅ Success (if cloud is configured) |
| PC → Server web | Open browser → `lsl.edu` | ✅ Shows university page |
| DHCP check | `ipconfig` on any PC | ✅ Shows auto-assigned IP |

---

## 📄 Documentation Checklist (for Report)

Your report should contain:

- [ ] **Title Page** – Name, USN, Course, Instructor
- [ ] **Problem Definition** – Copy from INFO.md Section 1
- [ ] **Organization Overview** – From INFO.md Section 2-3
- [ ] **Network Design** – Topology diagram (screenshot from Packet Tracer)
- [ ] **IP Addressing Table** – The full subnet table
- [ ] **VLAN Table** – VLAN IDs and departments
- [ ] **Configuration Commands** – All CLI commands used
- [ ] **Security Implementation** – ACL rules explained
- [ ] **Testing Results** – Ping screenshots showing success/failure
- [ ] **Scalability Discussion** – How the network can grow
- [ ] **Conclusion**

---

## 🧠 Viva Preparation (Quick Answers)

| Question | Answer |
|----------|--------|
| What is VLAN? | Virtual LAN – logically segments a network into isolated broadcast domains without separate physical switches |
| Why subnetting? | Divides a large network into smaller manageable segments, reduces broadcast traffic, improves security |
| What is DHCP? | Dynamic Host Configuration Protocol – automatically assigns IP addresses to devices |
| What is ACL? | Access Control List – filters network traffic based on rules (permit/deny) applied to router interfaces |
| Why hierarchical topology? | Provides scalability, redundancy, easy management with clear Core/Distribution/Access layers |
| What is NAT? | Network Address Translation – translates private IPs to public IP for internet access |
| What is Router-on-a-Stick? | Inter-VLAN routing using sub-interfaces on a single router physical interface with 802.1Q trunking |
| What is trunk port? | A switch port that carries traffic for multiple VLANs using 802.1Q tagging |

---

## ⚠️ Online Certification (10 Marks)

> [!IMPORTANT]
> You MUST also complete this Cisco NetAcad course for the remaining 10 marks:
> 
> **Course:** [Networking Basics](https://www.netacad.com/courses/networking-basics?courseLang=en-US)
> 
> Complete 100% and download the certificate.

---

## 🚀 Execution Order (Priority)

1. **Build the topology** in Packet Tracer (device placement + cabling)
2. **Configure VLANs** on all switches
3. **Configure trunk ports** on switches
4. **Configure Router-on-a-Stick** (sub-interfaces)
5. **Configure DHCP** on router
6. **Configure Server** (DNS, HTTP)
7. **Configure NAT** for internet
8. **Apply ACLs** for security
9. **Set up wireless** access points
10. **Test everything** with pings
11. **Take screenshots** of all tests
12. **Write the report**
13. **Complete the Cisco NetAcad certification**

---

## User Review Required

> [!IMPORTANT]
> **Before you start building in Packet Tracer, confirm:**
> 1. Do you have Cisco Packet Tracer installed? Which version?
> 2. Do you want me to create a ready-made report/documentation template?
> 3. Do you need help with the Cisco NetAcad certification course?
> 4. Is there a specific deadline for this IA3?
> 5. Should I create a visual topology diagram for your report?
