# 📡 LSL University – Cisco Packet Tracer Step-by-Step Guide
### Computer Networks IA3 | Smart College Network Implementation

---

> **⚠️ BEFORE YOU START:** Save your Packet Tracer file as `LSL_University_Network.pkt` right away. Save frequently (Ctrl+S) throughout this guide.

---

## 📐 NETWORK OVERVIEW (What You're Building)

```
                        [SRV1 - Server]
                             |
                      ══════════════
                      ║ Core-Router ║  (Cisco 2911)
                      ║    R1       ║
                      ══════════════
                     /      |       \       \
              Gig0/0    Gig0/1    Gig0/2
                /          |         \
         [SW-Admin]     [SW-Lab]  [SW-Faculty] ── [SW-Hostel]
          (VLAN 10)     (VLAN 30)  (VLAN 20)       (VLAN 40)
          /  |  \        /  |  \    /  |  \          /  |  \
       PC1  PC2  PC3  PC1  PC2 PC3 PC1 PC2 PC3    PC1 PC2 PC3
```

### 🗂️ VLAN & IP Plan at a Glance

| VLAN | Department | Network         | Gateway      | Server/DNS      |
|------|------------|-----------------|--------------|-----------------|
| 10   | Admin      | 192.168.10.0/24 | 192.168.10.1 | 192.168.10.100  |
| 20   | Faculty    | 192.168.20.0/24 | 192.168.20.1 | 192.168.10.100  |
| 30   | Lab        | 192.168.30.0/24 | 192.168.30.1 | 192.168.10.100  |
| 40   | Hostel     | 192.168.40.0/24 | 192.168.40.1 | 192.168.10.100  |

---

## 🖥️ DEVICES YOU NEED (Full List)

| # | Device Name     | Model               | Quantity |
|---|-----------------|---------------------|----------|
| 1 | R1 (Router)     | Cisco 2911          | 1        |
| 2 | SW-Admin        | Cisco 2960-24TT     | 1        |
| 3 | SW-Faculty      | Cisco 2960-24TT     | 1        |
| 4 | SW-Lab          | Cisco 2960-24TT     | 1        |
| 5 | SW-Hostel       | Cisco 2960-24TT     | 1        |
| 6 | SRV1 (Server)   | Server-PT           | 1        |
| 7 | Admin-PC1       | PC-PT               | 1        |
| 8 | Admin-PC2       | PC-PT               | 1        |
| 9 | Admin-PC3       | PC-PT               | 1        |
| 10| Faculty-PC1     | PC-PT               | 1        |
| 11| Faculty-PC2     | PC-PT               | 1        |
| 12| Faculty-PC3     | PC-PT               | 1        |
| 13| Lab-PC1         | PC-PT               | 1        |
| 14| Lab-PC2         | PC-PT               | 1        |
| 15| Lab-PC3         | PC-PT               | 1        |
| 16| Hostel-PC1      | PC-PT               | 1        |
| 17| Hostel-PC2      | PC-PT               | 1        |
| 18| Hostel-PC3      | PC-PT               | 1        |

**Total: 1 Router + 4 Switches + 1 Server + 12 PCs = 18 devices**

---

---

# ══ PHASE 1: OPEN PACKET TRACER & PLACE DEVICES ══

## Step 1.1 – Open Cisco Packet Tracer

1. Double-click the **Cisco Packet Tracer** icon on your desktop (or search it in the Start Menu).
2. Log in with your **Cisco NetAcad credentials** if prompted.
3. Click **File → New** to open a blank workspace.
4. Immediately click **File → Save As** and name it: `LSL_University_Network.pkt`

---

## Step 1.2 – Place the Router (R1)

1. At the **bottom-left panel**, click the **Network Devices** icon (looks like a router/switch icon).
2. Click **Routers** in the sub-category.
3. Find **2911** in the device list.
4. **Click and drag** the **2911** router onto the **center-top** of the canvas.
5. **Double-click** the router to rename it:
   - Go to **Config** tab → Change **Display Name** to: `R1`
   - Change **Hostname** to: `R1`

---

## Step 1.3 – Place the 4 Switches

1. In the bottom panel, click **Network Devices → Switches**.
2. Find **2960-24TT** in the list.
3. Drag **4 copies** of it onto the canvas, arranged in a **row below the router**:

   | Switch     | Position on Canvas     |
   |------------|------------------------|
   | SW-Admin   | Bottom-left            |
   | SW-Faculty | Center-left            |
   | SW-Lab     | Center-right           |
   | SW-Hostel  | Bottom-right           |

4. **Label each switch** by double-clicking it:
   - Go to **Config tab → Display Name** → type the switch name

---

## Step 1.4 – Place the Server (SRV1)

1. In the bottom panel, click **End Devices**.
2. Find **Server-PT**.
3. Drag it to the **top area**, near the router.
4. Double-click → Rename to `SRV1`.

---

## Step 1.5 – Place the 12 PCs

> You need 3 PCs per switch (Admin, Faculty, Lab, Hostel) = **12 PCs total**.

1. In the bottom panel, click **End Devices → PC-PT**.
2. Drag **3 PCs near each switch**:

   | PCs              | Place near...  |
   |------------------|----------------|
   | Admin-PC1, 2, 3  | SW-Admin       |
   | Faculty-PC1, 2, 3| SW-Faculty     |
   | Lab-PC1, 2, 3    | SW-Lab         |
   | Hostel-PC1, 2, 3 | SW-Hostel      |

3. **Label each PC** by double-clicking → Config → Display Name.

> ✅ Your canvas should now have **18 devices** placed. Take a screenshot for your report!

---

---

# ══ PHASE 2: CABLE ALL DEVICES ══

> **Cable rules:**
> - PC → Switch = **Copper Straight-Through** (🟠 orange)
> - Switch → Router = **Copper Straight-Through** (🟠 orange)
> - Switch → Switch (if connecting two switches) = **Copper Crossover** (🔵 blue)
> - Server → Switch = **Copper Straight-Through** (🟠 orange)

To add a cable:
1. Click the **lightning bolt icon** (Connections) in the bottom panel.
2. Select cable type.
3. Click the **source device**, then select the **port**.
4. Click the **destination device**, then select the **port**.

---

## Step 2.1 – Connect Server to SW-Admin

| From  | Port        | To       | Port             | Cable Type            |
|-------|-------------|----------|------------------|-----------------------|
| SRV1  | FastEthernet0 | SW-Admin | FastEthernet0/24 | Copper Straight-Through |

---

## Step 2.2 – Connect Admin PCs to SW-Admin

| From        | Port          | To       | Port              | Cable Type            |
|-------------|---------------|----------|-------------------|-----------------------|
| Admin-PC1   | FastEthernet0 | SW-Admin | FastEthernet0/1   | Copper Straight-Through |
| Admin-PC2   | FastEthernet0 | SW-Admin | FastEthernet0/2   | Copper Straight-Through |
| Admin-PC3   | FastEthernet0 | SW-Admin | FastEthernet0/3   | Copper Straight-Through |

---

## Step 2.3 – Connect Faculty PCs to SW-Faculty

| From         | Port          | To         | Port              | Cable Type            |
|--------------|---------------|------------|-------------------|-----------------------|
| Faculty-PC1  | FastEthernet0 | SW-Faculty | FastEthernet0/1   | Copper Straight-Through |
| Faculty-PC2  | FastEthernet0 | SW-Faculty | FastEthernet0/2   | Copper Straight-Through |
| Faculty-PC3  | FastEthernet0 | SW-Faculty | FastEthernet0/3   | Copper Straight-Through |

---

## Step 2.4 – Connect Lab PCs to SW-Lab

| From     | Port          | To      | Port              | Cable Type            |
|----------|---------------|---------|-------------------|-----------------------|
| Lab-PC1  | FastEthernet0 | SW-Lab  | FastEthernet0/1   | Copper Straight-Through |
| Lab-PC2  | FastEthernet0 | SW-Lab  | FastEthernet0/2   | Copper Straight-Through |
| Lab-PC3  | FastEthernet0 | SW-Lab  | FastEthernet0/3   | Copper Straight-Through |

---

## Step 2.5 – Connect Hostel PCs to SW-Hostel

| From        | Port          | To         | Port              | Cable Type            |
|-------------|---------------|------------|-------------------|-----------------------|
| Hostel-PC1  | FastEthernet0 | SW-Hostel  | FastEthernet0/1   | Copper Straight-Through |
| Hostel-PC2  | FastEthernet0 | SW-Hostel  | FastEthernet0/2   | Copper Straight-Through |
| Hostel-PC3  | FastEthernet0 | SW-Hostel  | FastEthernet0/3   | Copper Straight-Through |

---

## Step 2.6 – Connect Switches to Router (THE MOST IMPORTANT CABLES)

| From     | Port (Switch)         | To (Router) | Port                    | Cable Type            |
|----------|-----------------------|-------------|-------------------------|-----------------------|
| SW-Admin   | GigabitEthernet0/1  | R1          | GigabitEthernet0/0      | Copper Straight-Through |
| SW-Faculty | GigabitEthernet0/1  | R1          | GigabitEthernet0/2      | Copper Straight-Through |
| SW-Lab     | GigabitEthernet0/1  | R1          | GigabitEthernet0/1      | Copper Straight-Through |
| SW-Lab     | GigabitEthernet0/2  | SW-Hostel   | GigabitEthernet0/2      | **Copper Crossover**  |

> 📝 NOTE: SW-Hostel connects to SW-Lab (not directly to the router), using a **crossover cable**.

---

> ✅ After cabling, all link lights should turn **green** (may take a few seconds for STP to converge). If any stay **orange**, wait 30 seconds.

---

---

# ══ PHASE 3: CONFIGURE THE SWITCHES ══

> **How to open the CLI on a switch:**
> 1. **Click** on the switch.
> 2. Go to the **CLI** tab.
> 3. Press **Enter** if you see `Press ENTER to get started`.
> 4. You are now in the switch terminal.

---

## Step 3.1 – Configure SW-Admin

Click on **SW-Admin** → **CLI tab** → type the following commands **line by line** (press Enter after each):

```
enable
configure terminal
hostname SW-Admin

vlan 10
 name Admin
exit

interface GigabitEthernet0/1
 switchport mode trunk
 switchport trunk allowed vlan 10
 exit

interface FastEthernet0/1
 switchport mode access
 switchport access vlan 10
 exit

interface FastEthernet0/2
 switchport mode access
 switchport access vlan 10
 exit

interface FastEthernet0/3
 switchport mode access
 switchport access vlan 10
 exit

interface FastEthernet0/24
 switchport mode access
 switchport access vlan 10
 exit

end
write memory
```

> ✅ You should see `Building configuration... [OK]` after `write memory`.

---

## Step 3.2 – Configure SW-Faculty

Click on **SW-Faculty** → **CLI tab**:

```
enable
configure terminal
hostname SW-Faculty

vlan 20
 name Faculty
exit

interface GigabitEthernet0/1
 switchport mode trunk
 switchport trunk allowed vlan 20
 exit

interface FastEthernet0/1
 switchport mode access
 switchport access vlan 20
 exit

interface FastEthernet0/2
 switchport mode access
 switchport access vlan 20
 exit

interface FastEthernet0/3
 switchport mode access
 switchport access vlan 20
 exit

end
write memory
```

---

## Step 3.3 – Configure SW-Lab

Click on **SW-Lab** → **CLI tab**:

```
enable
configure terminal
hostname SW-Lab

vlan 30
 name Lab
exit

interface GigabitEthernet0/1
 switchport mode trunk
 switchport trunk allowed vlan 30
 exit

interface GigabitEthernet0/2
 switchport mode trunk
 switchport trunk allowed vlan 40
 exit

interface FastEthernet0/1
 switchport mode access
 switchport access vlan 30
 exit

interface FastEthernet0/2
 switchport mode access
 switchport access vlan 30
 exit

interface FastEthernet0/3
 switchport mode access
 switchport access vlan 30
 exit

end
write memory
```

> 📝 Note: `GigabitEthernet0/2` on SW-Lab is the uplink to SW-Hostel, so it carries VLAN 40 traffic.

---

## Step 3.4 – Configure SW-Hostel

Click on **SW-Hostel** → **CLI tab**:

```
enable
configure terminal
hostname SW-Hostel

vlan 40
 name Hostel
exit

interface GigabitEthernet0/2
 switchport mode trunk
 switchport trunk allowed vlan 40
 exit

interface FastEthernet0/1
 switchport mode access
 switchport access vlan 40
 exit

interface FastEthernet0/2
 switchport mode access
 switchport access vlan 40
 exit

interface FastEthernet0/3
 switchport mode access
 switchport access vlan 40
 exit

end
write memory
```

---

---

# ══ PHASE 4: CONFIGURE THE ROUTER (R1) ══

> **How to open the CLI on the router:**
> 1. **Click** on **R1**.
> 2. Go to the **CLI tab**.
> 3. If prompted `Continue with configuration dialog? [yes/no]:` → type `no` and press Enter.
> 4. Press **Enter** again to get the `Router>` prompt.

---

## Step 4.1 – Basic Router Setup

```
enable
configure terminal
hostname R1
no ip domain-lookup
```

---

## Step 4.2 – Configure Router-on-a-Stick for Inter-VLAN Routing

This is the **heart of the network**. We create sub-interfaces on Gig0/0 for VLANs 10 and 20 (connected to SW-Admin and SW-Faculty), and on Gig0/1 for VLANs 30 and 40 (connected to SW-Lab and SW-Hostel).

```
interface GigabitEthernet0/0
 no ip address
 no shutdown
 exit

interface GigabitEthernet0/0.10
 encapsulation dot1Q 10
 ip address 192.168.10.1 255.255.255.0
 no shutdown
 exit

interface GigabitEthernet0/0.20
 encapsulation dot1Q 20
 ip address 192.168.20.1 255.255.255.0
 no shutdown
 exit

interface GigabitEthernet0/1
 no ip address
 no shutdown
 exit

interface GigabitEthernet0/1.30
 encapsulation dot1Q 30
 ip address 192.168.30.1 255.255.255.0
 no shutdown
 exit

interface GigabitEthernet0/1.40
 encapsulation dot1Q 40
 ip address 192.168.40.1 255.255.255.0
 no shutdown
 exit
```

> ⚠️ **Important:** The physical interface (Gig0/0) must be `no shutdown` and have `no ip address`. The IPs go on the **sub-interfaces** (.10, .20, etc.).

---

## Step 4.3 – Configure DHCP Pools

This makes the router automatically assign IP addresses to PCs (so PCs don't need manual IPs).

```
ip dhcp excluded-address 192.168.10.1 192.168.10.10
ip dhcp excluded-address 192.168.20.1 192.168.20.10
ip dhcp excluded-address 192.168.30.1 192.168.30.10
ip dhcp excluded-address 192.168.40.1 192.168.40.10

ip dhcp pool ADMIN
 network 192.168.10.0 255.255.255.0
 default-router 192.168.10.1
 dns-server 192.168.10.100
 exit

ip dhcp pool FACULTY
 network 192.168.20.0 255.255.255.0
 default-router 192.168.20.1
 dns-server 192.168.10.100
 exit

ip dhcp pool STUDENTS
 network 192.168.30.0 255.255.255.0
 default-router 192.168.30.1
 dns-server 192.168.10.100
 exit

ip dhcp pool LABS
 network 192.168.40.0 255.255.255.0
 default-router 192.168.40.1
 dns-server 192.168.10.100
 exit
```

---

## Step 4.4 – Configure Security (ACL)

This blocks Lab and Hostel users from accessing the Admin network.

```
ip access-list extended ADMIN-PROTECT
 deny ip 192.168.30.0 0.0.0.255 192.168.10.0 0.0.0.255
 deny ip 192.168.40.0 0.0.0.255 192.168.10.0 0.0.0.255
 permit ip any any
 exit

interface GigabitEthernet0/0.10
 ip access-group ADMIN-PROTECT in
 exit
```

---

## Step 4.5 – Password Protect the Router

```
enable secret lsl@admin2026

line console 0
 password console123
 login
 exit

line vty 0 4
 password remote123
 login
 exit

service password-encryption

banner motd #
*** LSL University Smart College Network ***
*** Authorized Access Only              ***
#
```

---

## Step 4.6 – Save the Router Config

```
end
write memory
```

> ✅ You should see: `Building configuration... [OK]`

---

---

# ══ PHASE 5: CONFIGURE THE SERVER (SRV1) ══

## Step 5.1 – Set the Server IP (Static)

1. Click on **SRV1**.
2. Go to the **Desktop** tab.
3. Click **IP Configuration**.
4. Select **Static** radio button.
5. Enter:

   | Field         | Value             |
   |---------------|-------------------|
   | IP Address    | `192.168.10.100`  |
   | Subnet Mask   | `255.255.255.0`   |
   | Default Gateway | `192.168.10.1`  |
   | DNS Server    | `192.168.10.100`  |

6. Close the window.

---

## Step 5.2 – Enable DNS Service on Server

1. Click on **SRV1**.
2. Go to the **Services** tab.
3. Click **DNS** in the left menu.
4. Make sure it says **On**.
5. Add a DNS record:
   - **Name:** `lsl.edu`
   - **Address:** `192.168.10.100`
   - Click **Add**.

---

## Step 5.3 – Enable HTTP Service on Server

1. Still in **SRV1 → Services tab**.
2. Click **HTTP** in the left menu.
3. Make sure HTTP is **On**.
4. Click on `index.html` and edit it to say:
   ```html
   <html><body><h1>Welcome to LSL University!</h1></body></html>
   ```
5. Click **Save**.

---

---

# ══ PHASE 6: SET PC IP ADDRESSES ══

> Since DHCP is configured on the router, PCs just need to be set to **DHCP mode** and they will auto-get their IPs.

**For EACH of the 12 PCs**, do the following:

1. **Click** on the PC.
2. Go to the **Desktop** tab.
3. Click **IP Configuration**.
4. Select **DHCP** radio button.

> Wait 5-10 seconds. The PC should show an auto-assigned IP address like:
> - Admin PCs → `192.168.10.11`, `192.168.10.12`, `192.168.10.13`
> - Faculty PCs → `192.168.20.11`, `192.168.20.12`, etc.

**If DHCP doesn't work**, set the IPs manually using the Static table below:

### Manual IP Reference Table (if DHCP fails)

| Device      | IP Address       | Subnet Mask     | Default Gateway | DNS Server      |
|-------------|------------------|-----------------|-----------------|-----------------|
| SRV1        | 192.168.10.100   | 255.255.255.0   | 192.168.10.1    | 192.168.10.100  |
| Admin-PC1   | 192.168.10.11    | 255.255.255.0   | 192.168.10.1    | 192.168.10.100  |
| Admin-PC2   | 192.168.10.12    | 255.255.255.0   | 192.168.10.1    | 192.168.10.100  |
| Admin-PC3   | 192.168.10.13    | 255.255.255.0   | 192.168.10.1    | 192.168.10.100  |
| Faculty-PC1 | 192.168.20.11    | 255.255.255.0   | 192.168.20.1    | 192.168.10.100  |
| Faculty-PC2 | 192.168.20.12    | 255.255.255.0   | 192.168.20.1    | 192.168.10.100  |
| Faculty-PC3 | 192.168.20.13    | 255.255.255.0   | 192.168.20.1    | 192.168.10.100  |
| Lab-PC1     | 192.168.30.11    | 255.255.255.0   | 192.168.30.1    | 192.168.10.100  |
| Lab-PC2     | 192.168.30.12    | 255.255.255.0   | 192.168.30.1    | 192.168.10.100  |
| Lab-PC3     | 192.168.30.13    | 255.255.255.0   | 192.168.30.1    | 192.168.10.100  |
| Hostel-PC1  | 192.168.40.11    | 255.255.255.0   | 192.168.40.1    | 192.168.10.100  |
| Hostel-PC2  | 192.168.40.12    | 255.255.255.0   | 192.168.40.1    | 192.168.10.100  |
| Hostel-PC3  | 192.168.40.13    | 255.255.255.0   | 192.168.40.1    | 192.168.10.100  |

---

---

# ══ PHASE 7: TEST THE NETWORK ══

> How to use ping: Click on a PC → **Desktop tab** → **Command Prompt** → type `ping <IP>`

---

## Test 1 – Admin PC can reach Faculty PC (Inter-VLAN routing works)

1. Click **Admin-PC1** → Desktop → Command Prompt.
2. Type:
   ```
   ping 192.168.20.11
   ```
3. **Expected result: `Reply from 192.168.20.11`** ✅

---

## Test 2 – Admin PC can reach Lab PC (Inter-VLAN routing works)

1. Click **Admin-PC1** → Desktop → Command Prompt.
2. Type:
   ```
   ping 192.168.30.11
   ```
3. **Expected result: `Reply from 192.168.30.11`** ✅

---

## Test 3 – Lab PC CANNOT reach Admin PC (ACL blocking works)

1. Click **Lab-PC1** → Desktop → Command Prompt.
2. Type:
   ```
   ping 192.168.10.11
   ```
3. **Expected result: `Request timeout` or `Destination host unreachable`** ✅ (This SHOULD fail — ACL is working!)

---

## Test 4 – Hostel PC CANNOT reach Admin PC (ACL blocking works)

1. Click **Hostel-PC1** → Desktop → Command Prompt.
2. Type:
   ```
   ping 192.168.10.11
   ```
3. **Expected result: `Request timeout`** ✅ (Should fail — ACL is working!)

---

## Test 5 – Any PC can reach the Server

1. Click **Faculty-PC1** → Desktop → Command Prompt.
2. Type:
   ```
   ping 192.168.10.100
   ```
3. **Expected result: `Reply from 192.168.10.100`** ✅

---

## Test 6 – DHCP is working (check IP was auto-assigned)

1. Click any PC → Desktop → Command Prompt.
2. Type:
   ```
   ipconfig
   ```
3. **Expected result:** Shows an IP in the correct subnet (e.g., 192.168.10.11 for Admin PCs) ✅

---

## Test 7 – Web Server accessible via browser

1. Click **Admin-PC1** → Desktop → **Web Browser**.
2. Type in the URL bar: `http://192.168.10.100`
3. **Expected result:** "Welcome to LSL University!" page loads ✅

---

## Test 8 – Faculty PC can reach Hostel PC (faculty can talk to all)

1. Click **Faculty-PC1** → Desktop → Command Prompt.
2. Type:
   ```
   ping 192.168.40.11
   ```
3. **Expected result: `Reply from 192.168.40.11`** ✅

---

> 📸 **TAKE SCREENSHOTS of every test!** You need these for your report.

---

---

# ══ PHASE 8: VERIFY ROUTER CONFIGURATION ══

Click on **R1** → CLI tab, and run these verification commands:

```
show ip interface brief
```
> You should see all interfaces as `up/up`.

```
show ip dhcp binding
```
> Shows all IPs assigned by DHCP.

```
show running-config
```
> Shows the full current configuration (good to screenshot for your report).

```
show vlan brief
```
> Run this on each **switch** to verify VLANs are created.

---

---

# ══ PHASE 9: COMMON PROBLEMS & FIXES ══

| Problem | Cause | Fix |
|---------|-------|-----|
| Links stay orange/red | STP convergence or wrong cable | Wait 30 sec, or check cable type |
| PC can't ping gateway | PC IP or VLAN misconfigured | Check PC IP, check switch VLAN config |
| DHCP not giving IPs | Trunk port not set correctly | Verify `switchport mode trunk` on switch Gig0/1 |
| Inter-VLAN ping fails | Sub-interface not configured | Check `show ip interface brief` on router |
| ACL not blocking | ACL not applied to interface | Verify `ip access-group ADMIN-PROTECT in` on Gig0/0.10 |
| Can't access web server | DNS not configured or HTTP off | Check SRV1 → Services → HTTP is ON |
| "% Invalid input" error | In wrong config mode | Type `enable` then `configure terminal` first |

---

---

# ══ QUICK REFERENCE – ALL CLI COMMANDS ══

## Router R1 – Complete Final Config

```
enable
configure terminal
hostname R1
no ip domain-lookup

! ─── INTERFACES ───
interface GigabitEthernet0/0
 no ip address
 no shutdown
 exit

interface GigabitEthernet0/0.10
 encapsulation dot1Q 10
 ip address 192.168.10.1 255.255.255.0
 ip access-group ADMIN-PROTECT in
 no shutdown
 exit

interface GigabitEthernet0/0.20
 encapsulation dot1Q 20
 ip address 192.168.20.1 255.255.255.0
 no shutdown
 exit

interface GigabitEthernet0/1
 no ip address
 no shutdown
 exit

interface GigabitEthernet0/1.30
 encapsulation dot1Q 30
 ip address 192.168.30.1 255.255.255.0
 no shutdown
 exit

interface GigabitEthernet0/1.40
 encapsulation dot1Q 40
 ip address 192.168.40.1 255.255.255.0
 no shutdown
 exit

! ─── DHCP ───
ip dhcp excluded-address 192.168.10.1 192.168.10.10
ip dhcp excluded-address 192.168.20.1 192.168.20.10
ip dhcp excluded-address 192.168.30.1 192.168.30.10
ip dhcp excluded-address 192.168.40.1 192.168.40.10

ip dhcp pool ADMIN
 network 192.168.10.0 255.255.255.0
 default-router 192.168.10.1
 dns-server 192.168.10.100
 exit

ip dhcp pool FACULTY
 network 192.168.20.0 255.255.255.0
 default-router 192.168.20.1
 dns-server 192.168.10.100
 exit

ip dhcp pool STUDENTS
 network 192.168.30.0 255.255.255.0
 default-router 192.168.30.1
 dns-server 192.168.10.100
 exit

ip dhcp pool LABS
 network 192.168.40.0 255.255.255.0
 default-router 192.168.40.1
 dns-server 192.168.10.100
 exit

! ─── ACL ───
ip access-list extended ADMIN-PROTECT
 deny ip 192.168.30.0 0.0.0.255 192.168.10.0 0.0.0.255
 deny ip 192.168.40.0 0.0.0.255 192.168.10.0 0.0.0.255
 permit ip any any
 exit

! ─── SECURITY ───
enable secret lsl@admin2026
service password-encryption

line console 0
 password console123
 login
 exit

line vty 0 4
 password remote123
 login
 exit

end
write memory
```

---

## SW-Admin – Complete Final Config

```
enable
configure terminal
hostname SW-Admin
vlan 10
 name Admin
exit
interface GigabitEthernet0/1
 switchport mode trunk
 switchport trunk allowed vlan 10
 exit
interface range FastEthernet0/1-3
 switchport mode access
 switchport access vlan 10
 exit
interface FastEthernet0/24
 switchport mode access
 switchport access vlan 10
 exit
end
write memory
```

---

## SW-Faculty – Complete Final Config

```
enable
configure terminal
hostname SW-Faculty
vlan 20
 name Faculty
exit
interface GigabitEthernet0/1
 switchport mode trunk
 switchport trunk allowed vlan 20
 exit
interface range FastEthernet0/1-3
 switchport mode access
 switchport access vlan 20
 exit
end
write memory
```

---

## SW-Lab – Complete Final Config

```
enable
configure terminal
hostname SW-Lab
vlan 30
 name Lab
exit
interface GigabitEthernet0/1
 switchport mode trunk
 switchport trunk allowed vlan 30
 exit
interface GigabitEthernet0/2
 switchport mode trunk
 switchport trunk allowed vlan 40
 exit
interface range FastEthernet0/1-3
 switchport mode access
 switchport access vlan 30
 exit
end
write memory
```

---

## SW-Hostel – Complete Final Config

```
enable
configure terminal
hostname SW-Hostel
vlan 40
 name Hostel
exit
interface GigabitEthernet0/2
 switchport mode trunk
 switchport trunk allowed vlan 40
 exit
interface range FastEthernet0/1-3
 switchport mode access
 switchport access vlan 40
 exit
end
write memory
```

---

---

# ══ FINAL CHECKLIST ══

Before submitting, verify each item:

- [ ] **R1 router placed** (Cisco 2911)
- [ ] **4 switches placed** (SW-Admin, SW-Faculty, SW-Lab, SW-Hostel) — Cisco 2960-24TT
- [ ] **1 server placed** (SRV1) with IP `192.168.10.100`
- [ ] **12 PCs placed** (3 per switch) with correct names
- [ ] **All cables connected** correctly (straight-through & crossover)
- [ ] **SW-Admin VLAN 10** configured + trunk port to router
- [ ] **SW-Faculty VLAN 20** configured + trunk port to router
- [ ] **SW-Lab VLAN 30** configured + trunk port to router + trunk to SW-Hostel
- [ ] **SW-Hostel VLAN 40** configured + trunk port from SW-Lab
- [ ] **Router sub-interfaces** created for all 4 VLANs
- [ ] **DHCP pools** configured for all 4 departments
- [ ] **ACL ADMIN-PROTECT** blocking Lab+Hostel → Admin
- [ ] **Router passwords** set (enable secret + console + vty)
- [ ] **Server DNS** configured (`lsl.edu` → `192.168.10.100`)
- [ ] **Server HTTP** enabled with welcome page
- [ ] **DHCP test:** PCs auto-receive correct IPs ✅
- [ ] **Inter-VLAN ping:** Admin↔Faculty works ✅
- [ ] **ACL test:** Lab→Admin blocked ✅
- [ ] **ACL test:** Hostel→Admin blocked ✅
- [ ] **Web browser test:** `http://192.168.10.100` shows university page ✅
- [ ] **Screenshots** taken of all test results

---

---

# ══ VIVA CHEAT SHEET ══

| Question | Answer |
|---|---|
| **What is VLAN?** | Virtual LAN – logically segments a network into isolated broadcast domains without separate physical switches |
| **What is Router-on-a-Stick?** | A technique where a single router interface handles multiple VLANs using sub-interfaces with 802.1Q trunk encapsulation |
| **What is a trunk port?** | A switch port that carries traffic for multiple VLANs using 802.1Q tagging |
| **What is DHCP?** | Dynamic Host Configuration Protocol – automatically assigns IP addresses, subnet mask, gateway, and DNS to devices |
| **What is ACL?** | Access Control List – filters network traffic based on permit/deny rules applied to router interfaces |
| **Why use subnetting?** | Divides large networks into smaller segments, reduces broadcast traffic, improves performance and security |
| **What is dot1Q?** | IEEE 802.1Q standard for VLAN tagging – adds a 4-byte tag to frames to identify which VLAN they belong to |
| **Why hierarchical topology?** | Provides scalability, easy management, and redundancy with clear Core/Distribution/Access layers |
| **What is NAT?** | Network Address Translation – translates private internal IPs to a public IP for internet communication |
| **IP of Admin gateway?** | 192.168.10.1 |
| **IP of Faculty gateway?** | 192.168.20.1 |
| **IP of Lab gateway?** | 192.168.30.1 |
| **IP of Hostel gateway?** | 192.168.40.1 |
| **What does the ACL block?** | Lab (192.168.30.x) and Hostel (192.168.40.x) from accessing admin network (192.168.10.x) |

---

*LSL University – Computer Networks IA3 | Smart College Network*
