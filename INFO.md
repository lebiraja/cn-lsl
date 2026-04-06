# 📡 Smart College Network Design  
## LSL University – Computer Networks IA 3 Project

---

## 1. 🧠 Problem Definition

LSL University requires a secure, scalable, and efficient network infrastructure to support academic, administrative, and residential operations. The network must provide seamless communication, internet access, centralized services, and secure data handling across multiple departments and buildings.

---

## 2. 🏫 Organization Overview

**University Name:** LSL University  
**Blocks:**
- Admin Block
- Main Academic Block
- Hostel Block  

**Departments:**
- Administration
- Faculty
- Students
- IT Support  

---

## 3. 👥 User Requirements

| Category | Number of Users |
|----------|----------------|
| Admin Staff | 10 |
| Faculty | 20 |
| Students | 100 |
| Lab Systems | 50 |
| **Total Devices** | ~180 |

---

## 4. 🌐 Network Scope

- **LAN:** Internal communication within campus  
- **WAN:** Internet connectivity  
- **Wireless LAN:** WiFi access in hostel and student areas  

### Network Types:
- Wired LAN (labs, admin offices)
- Wireless LAN (students, hostel)

---

## 5. 🧱 Network Architecture

### Topology:
- **Hierarchical Star Topology**

### Layers:
1. Core Layer → Router
2. Distribution Layer → Switches
3. Access Layer → End Devices

---

## 6. 🖥️ Devices Used

### Core Devices:
- 1 Router (Internet + Routing)
- 4 Switches:
  - Admin Switch
  - Academic Switch
  - Lab Switch
  - Hostel Switch
- 2 Wireless Access Points
- 1 Server

### End Devices:
- PCs (Admin + Labs)
- Laptops (Faculty + Students)
- Printers

---

## 7. 🔢 IP Addressing Scheme

**Network Range:** `192.168.0.0/16`

| Department | Subnet | IP Range |
|------------|--------|----------|
| Admin | 192.168.10.0/24 | 192.168.10.1 – 254 |
| Faculty | 192.168.20.0/24 | 192.168.20.1 – 254 |
| Students | 192.168.30.0/24 | 192.168.30.1 – 254 |
| Labs | 192.168.40.0/24 | 192.168.40.1 – 254 |
| Hostel WiFi | 192.168.50.0/24 | 192.168.50.1 – 254 |

---

## 8. 🧩 VLAN Design

| VLAN ID | Department |
|--------|-----------|
| 10 | Admin |
| 20 | Faculty |
| 30 | Students |
| 40 | Labs |
| 50 | Hostel |

---

## 9. ⚙️ Network Services

The following services will be implemented:

- **DHCP Server** → Automatic IP allocation  
- **DNS Server** → Domain name resolution  
- **Web Server** → University website  
- **File Server** → Centralized storage  

---

## 10. 🌍 Internet Connectivity

- Single ISP connection
- Router connected to internet cloud
- NAT (Network Address Translation) enabled

---

## 11. 🔐 Security Measures

### Network Security:
- VLAN segmentation (isolates departments)
- ACL (Access Control Lists)

### Example Policies:
- Students cannot access Admin network
- Only IT Support can access all networks

### Additional Security:
- Password protection on devices
- Port security on switches
- Basic firewall rules on router

---

## 12. 📶 Wireless Network Design

- Access Point 1 → Main Block (Students)
- Access Point 2 → Hostel Block

SSID Examples:
- LSL_Students
- LSL_Hostel

Security:
- WPA2 Encryption

---

## 13. 📈 Scalability Plan

The network is designed for future expansion:

- Additional switches can be added easily
- IP range (/16) supports large growth
- VLANs allow adding new departments
- More access points can be deployed

---

## 14. 🧪 Implementation Plan (Packet Tracer)

Steps:
1. Place Router, Switches, Server, PCs
2. Connect using appropriate cables
3. Configure:
   - IP addressing
   - VLANs
   - Routing
   - DHCP
4. Add wireless access points
5. Configure security (ACL)

---

## 15. 📄 Documentation & Presentation

The project will include:

- Network topology diagram
- IP addressing table
- VLAN configuration
- Device configuration commands
- Security implementation
- Explanation of design choices

---

## 16. ✅ Conclusion

The Smart College Network for LSL University provides a secure, scalable, and efficient networking solution. It ensures proper communication between departments while maintaining security and allowing future expansion.

---
