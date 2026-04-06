
````markdown id="lsl-cn-ia3-full-guide"
# 📡 Smart College Network Implementation Guide  
## LSL University – Computer Networks IA 3 (Full Execution Plan)

---

# 🎯 OBJECTIVE

To design and implement a scalable, secure, and efficient network infrastructure for LSL University using Cisco Packet Tracer, fulfilling IA 3 evaluation criteria.

---

# 📌 IA 3 REQUIREMENTS (As per Instructor)

You must:

1. Design a real-world network infrastructure
2. Implement it using Packet Tracer
3. Include:
   - VLANs
   - IP Addressing
   - Routing
   - Network Services
   - Security (ACL, segmentation)
4. Provide proper documentation
5. Demonstrate scalability and real-world feasibility

---

# 🧱 PHASE 1: SETUP IN CISCO PACKET TRACER

## 1. Add Devices

### Core:
- 1 Router (e.g., 2911)
- 4 Switches (2960)

### End Devices:
- 10 PCs (Admin)
- 10 PCs (Faculty)
- 10 PCs (Students)
- 10 PCs (Labs)

(Note: You simulate few, not all 180)

### Others:
- 1 Server
- 2 Wireless Access Points
- Cloud (Internet)

---

## 2. Connect Devices

Use:
- **Copper Straight Through** (PC → Switch)
- **Crossover Cable** (Switch → Switch if needed)
- **Router → Switch** (Straight cable)

---

# 🌐 PHASE 2: IP ADDRESSING

Assign manually or via DHCP.

### Example:

| Device | IP |
|------|----|
| Admin PC | 192.168.10.2 |
| Faculty PC | 192.168.20.2 |
| Student PC | 192.168.30.2 |
| Lab PC | 192.168.40.2 |

Gateway:
- 192.168.X.1

---

# 🧩 PHASE 3: VLAN CONFIGURATION

## On Switch:

```bash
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
````

Assign ports:

```bash
interface fa0/1
switchport mode access
switchport access vlan 10
```

Repeat for all VLANs.

---

# 🔀 PHASE 4: INTER-VLAN ROUTING (Router-on-a-Stick)

## On Router:

```bash
enable
configure terminal

interface g0/0
no shutdown

interface g0/0.10
encapsulation dot1Q 10
ip address 192.168.10.1 255.255.255.0

interface g0/0.20
encapsulation dot1Q 20
ip address 192.168.20.1 255.255.255.0

interface g0/0.30
encapsulation dot1Q 30
ip address 192.168.30.1 255.255.255.0

interface g0/0.40
encapsulation dot1Q 40
ip address 192.168.40.1 255.255.255.0

interface g0/0.50
encapsulation dot1Q 50
ip address 192.168.50.1 255.255.255.0
```

---

# ⚙️ PHASE 5: DHCP CONFIGURATION

## On Router:

```bash
ip dhcp pool ADMIN
network 192.168.10.0 255.255.255.0
default-router 192.168.10.1

ip dhcp pool STUDENTS
network 192.168.30.0 255.255.255.0
default-router 192.168.30.1
```

---

# 🌍 PHASE 6: INTERNET (NAT)

```bash
interface g0/1
ip address dhcp
no shutdown

access-list 1 permit 192.168.0.0 0.0.255.255

ip nat inside source list 1 interface g0/1 overload
```

---

# 🔐 PHASE 7: SECURITY (ACL)

## Block Students from Admin:

```bash
access-list 100 deny ip 192.168.30.0 0.0.0.255 192.168.10.0 0.0.0.255
access-list 100 permit ip any any

interface g0/0.30
ip access-group 100 in
```

---

# 📶 PHASE 8: WIRELESS CONFIG

1. Add Access Point

2. Set SSID:

   * LSL_Students
   * LSL_Hostel

3. Enable:

   * WPA2 Security
   * Password: strongpassword

---

# 🧪 PHASE 9: TESTING

Perform:

* Ping between VLANs
* Ping internet
* Check DHCP
* Test ACL restrictions

---

# 📄 PHASE 10: DOCUMENTATION

Include:

1. Title Page
2. Problem Definition
3. Network Design
4. Topology Diagram
5. IP Table
6. VLAN Table
7. Configurations
8. Security Explanation
9. Scalability

---

# 📊 HOW TO SCORE FULL MARKS

| Section        | Tip                  |
| -------------- | -------------------- |
| Design         | Use VLAN + proper IP |
| Implementation | No errors in config  |
| Security       | MUST include ACL     |
| Documentation  | Clean & neat         |
| Scalability    | Explain clearly      |

---

# ⚠️ COMMON MISTAKES

* No VLAN → ❌
* No routing → ❌
* No ACL → ❌
* No explanation → ❌
* Only diagram → ❌

---

# 🎤 VIVA QUESTIONS (IMPORTANT)

Prepare answers for:

* What is VLAN?
* Why subnetting?
* What is DHCP?
* What is ACL?
* Why hierarchical topology?

---

# 🚀 FINAL CHECKLIST

✅ Packet Tracer file ready
✅ VLAN working
✅ Routing working
✅ DHCP working
✅ ACL applied
✅ Report completed

---

# 🏁 CONCLUSION

This implementation demonstrates a real-world, scalable, and secure network for LSL University. The design ensures proper segmentation, efficient communication, and future expansion capability.

---

```

---

