"""
Generate filled IA report for LSL University Smart College Network project.
Run: python3 generate_report.py
Output: teplate/23DC2008_iii_IA_report_LSL_FILLED.docx
"""
from docx import Document
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH

doc = Document("teplate/23DC2008 iii IA report and project template.docx")
paras = doc.paragraphs

# ── helper ───────────────────────────────────────────────────────────────────

def fill(idx, text, bold=False, size=12, font="Times New Roman", align=None):
    """Replace paragraph at paras[idx] with given text and formatting."""
    p = paras[idx]
    for run in p.runs:
        run.text = ""
    r = p.runs[0] if p.runs else p.add_run()
    r.text = text
    r.bold = bold
    r.font.size = Pt(size)
    r.font.name = font
    if align is not None:
        p.alignment = align

# ── content ──────────────────────────────────────────────────────────────────

TITLE = "LSL University Smart College Network Design and Implementation"
STUDENT = "Lebi Raja A  (Reg.No: 2347272)"

ABSTRACT = (
    "This report presents the design and implementation of a Smart College Network for LSL University "
    "using Cisco Packet Tracer. The project demonstrates a comprehensive hierarchical network "
    "infrastructure spanning seven departments across the university campus. The network accommodates "
    "52 devices: a Cisco 2911 core router, one distribution switch and seven access switches "
    "(Cisco 2960-24TT), two servers (DNS/HTTP and FTP), four wireless access points (WRT300N), "
    "three wireless laptops, and thirty-one wired PCs.\n"
    "Nine VLANs (10-90) map to Admin, Faculty, Lab, Hostel, Library, IT Department, Management, and "
    "Guest segments within the 192.168.0.0/16 address space. Router-on-a-Stick (ROAS) sub-interfaces "
    "on GigabitEthernet0/0 provide inter-VLAN routing. Centralised DHCP on R1 auto-assigns addresses "
    "per VLAN. Extended ACLs enforce zero-trust security between sensitive VLANs, and NAT overload "
    "provides shared internet access for all internal hosts.\n"
    "The project directly applies all six modules of course 23DC2008 - Computer Networks: "
    "protocol layers and switching (Module 1), application-layer services DNS/HTTP/FTP and "
    "transport-layer TCP/UDP (Module 2), IP addressing and routing (Module 3), switched LANs and "
    "VLANs (Module 4), ACL-based security and WPA2 cryptography (Module 5), and 802.11 wireless "
    "access point design (Module 6)."
)

MODULE1 = (
    "PROTOCOL LAYERS AND SERVICE MODELS\n"
    "The LSL University network strictly follows the five-layer Internet model:\n"
    "Physical Layer: Copper Straight-Through cables; GigabitEthernet backbone (1 Gbps) between "
    "R1 and SW-DIST and between SW-DIST and each access switch; FastEthernet (100 Mbps) to end devices.\n"
    "Data Link Layer: Eight Cisco 2960-24TT switches handle Ethernet framing, MAC learning, "
    "802.1Q VLAN tagging on trunk links, and STP loop prevention.\n"
    "Network Layer: Cisco 2911 router performs IP forwarding between all nine VLANs, runs DHCP, "
    "NAT, and ACL packet filtering.\n"
    "Transport Layer: DHCP/DNS use UDP; HTTP and FTP use TCP with reliability mechanisms.\n"
    "Application Layer: DNS, HTTP (Web), and FTP services hosted on SRV1 and SRV2.\n\n"
    "SWITCHING TECHNIQUES\n"
    "The network uses packet switching exclusively. SW-DIST and seven access switches perform "
    "store-and-forward Ethernet switching based on MAC address tables. No circuit switching is "
    "employed; bandwidth is shared efficiently among all 52 devices by statistical multiplexing "
    "within each VLAN.\n\n"
    "NETWORK TOPOLOGY - Hierarchical Three-Tier Star\n"
    "Core Layer: R1 (Cisco 2911) - routing, NAT, DHCP, ACL.\n"
    "Distribution Layer: SW-DIST (Cisco 2960-24TT) - trunks to all seven access switches.\n"
    "Access Layer: SW-Admin, SW-Faculty, SW-Lab, SW-Hostel, SW-Library, SW-IT, SW-Mgmt - "
    "each dedicated to one or two VLANs and directly connected to end devices.\n"
    "This design improves scalability, confines broadcast domains to individual VLANs, and "
    "simplifies fault isolation.\n\n"
    "ACCESS NETWORKS AND PHYSICAL MEDIA\n"
    "Wired Access: All 31 PCs and both servers use Copper Straight-Through cables to access switches.\n"
    "Wireless Access: Four WRT300N APs provide 802.11 coverage (AP1 - Students VLAN 30, "
    "AP2 - Hostel VLAN 50, AP3 - Library VLAN 60, AP4 - Guest VLAN 90).\n"
    "ISP Connection: R1 GigabitEthernet0/1 to Cloud-PT (simulated ISP).\n\n"
    "NETWORK PERFORMANCE CONSIDERATIONS\n"
    "Propagation delay is minimised on backbone GigabitEthernet links. Full-duplex operation "
    "eliminates collisions on all wired segments. Nine /24 subnets (each providing 254 usable "
    "addresses) limit broadcast traffic per VLAN. The /16 supernet permits growth to thousands "
    "of subnets without re-addressing.\n\n"
    "NETWORKS UNDER ATTACK - Threats Addressed\n"
    "VLAN segmentation limits lateral movement between departments. Extended ACLs block "
    "unauthorised inter-VLAN access (Lab to Admin, Hostel to Admin, Guest to all internal). "
    "Enable secret (MD5-hashed) and service password-encryption protect device configurations. "
    "WPA2-AES on all APs prevents wireless eavesdropping. MOTD banners provide legal notice "
    "of authorised-access-only policy."
)

MODULE2 = (
    "APPLICATION LAYER SERVICES DEPLOYED ON LSL UNIVERSITY NETWORK\n\n"
    "DNS - Domain Name System (SRV1, IP: 192.168.10.100)\n"
    "SRV1 hosts a DNS server with an A-record mapping lsl.edu to 192.168.10.100. All nine DHCP "
    "pools on R1 distribute SRV1's IP as the DNS server, so every VLAN client resolves the "
    "university domain via UDP port 53 queries to SRV1. This demonstrates the DNS client-server "
    "model, iterative resolution, and the role of DNS in URL-to-IP mapping before HTTP connections.\n\n"
    "HTTP - Web Server (SRV1, port 80)\n"
    "SRV1's HTTP service is enabled and the default index.html is customised to display: "
    "'Welcome to LSL University! - Expanded Smart College Network (52 Devices)'. Any VLAN client "
    "can open a web browser, navigate to http://192.168.10.100 or http://lsl.edu, and receive the "
    "HTML response. This illustrates the HTTP request-response cycle, persistent connections (HTTP/1.1), "
    "and the dependence on DNS resolution prior to TCP connection establishment.\n\n"
    "FTP - File Transfer Protocol (SRV2, IP: 192.168.10.101)\n"
    "SRV2 hosts an FTP server for centralised file storage. FTP uses TCP port 21 (control channel) "
    "and port 20 (data channel). This demonstrates the client-server file distribution model "
    "covered in Module 2, where authorised users from any VLAN can upload or download files reliably.\n\n"
    "Electronic Mail (Conceptual)\n"
    "SRV1's DNS infrastructure (A-records) forms the foundation for MX (Mail Exchanger) record-based "
    "email delivery, consistent with Module 2's coverage of SMTP, POP3, and IMAP.\n\n"
    "TRANSPORT LAYER\n\n"
    "Multiplexing and Demultiplexing\n"
    "Port numbers multiplex multiple services on the same IP address:\n"
    "DNS: UDP port 53; DHCP: UDP ports 67/68; HTTP: TCP port 80; FTP Control: TCP port 21; FTP Data: TCP port 20.\n"
    "The router sub-interfaces forward IP packets transparently; the server OS demultiplexes "
    "arriving segments to the correct application process.\n\n"
    "UDP - User Datagram Protocol\n"
    "DHCP and DNS use UDP for low-latency, connectionless message exchange. DHCP Discover is broadcast "
    "on UDP 68 to 67 before any IP address exists - UDP's connectionless nature is essential here. DNS "
    "queries/responses are short (typically less than 512 bytes) and tolerate occasional loss with retransmission "
    "at the application layer.\n\n"
    "TCP - Transmission Control Protocol\n"
    "HTTP and FTP use TCP for reliable, ordered delivery:\n"
    "Three-way handshake (SYN, SYN-ACK, ACK) establishes connection before data flow.\n"
    "Sequence numbers and acknowledgments guarantee ordered, loss-free delivery of web pages and files.\n"
    "Congestion control (slow-start, AIMD) prevents network overload from simultaneous downloads.\n"
    "Flow control (receiver window) prevents buffer overflow at SRV1/SRV2 under heavy client load.\n"
    "These mechanisms ensure that with 52 concurrent devices, HTTP and FTP sessions complete "
    "correctly across all nine VLANs."
)

MODULE3 = (
    "IP ADDRESSING SCHEME (IPv4)\n"
    "The 192.168.0.0/16 supernet is subdivided into nine /24 subnets, one per VLAN:\n"
    "VLAN 10 Admin: 192.168.10.0/24, Gateway: 192.168.10.1\n"
    "VLAN 20 Faculty: 192.168.20.0/24, Gateway: 192.168.20.1\n"
    "VLAN 30 Lab: 192.168.30.0/24, Gateway: 192.168.30.1\n"
    "VLAN 40 Hostel: 192.168.40.0/24, Gateway: 192.168.40.1\n"
    "VLAN 50 HostelWiFi: 192.168.50.0/24, Gateway: 192.168.50.1\n"
    "VLAN 60 Library: 192.168.60.0/24, Gateway: 192.168.60.1\n"
    "VLAN 70 IT Dept: 192.168.70.0/24, Gateway: 192.168.70.1\n"
    "VLAN 80 Management: 192.168.80.0/24, Gateway: 192.168.80.1\n"
    "VLAN 90 GuestWiFi: 192.168.90.0/24, Gateway: 192.168.90.1\n"
    "DHCP excluded addresses .1 to .10 per subnet reserve static infrastructure IPs. "
    "Dynamic pool range .11 to .254 serves all end devices automatically.\n\n"
    "ROUTER ARCHITECTURE: ROUTER-ON-A-STICK (ROAS)\n"
    "R1 (Cisco 2911) uses nine dot1Q sub-interfaces on a single physical GigabitEthernet0/0 trunk "
    "to serve all VLANs, eliminating the need for one physical port per VLAN:\n"
    "  interface GigabitEthernet0/0.10\n"
    "   encapsulation dot1Q 10\n"
    "   ip address 192.168.10.1 255.255.255.0\n"
    "Each sub-interface acts as the VLAN's default gateway and is marked 'ip nat inside'.\n\n"
    "FORWARDING AND ROUTING\n"
    "R1's routing table contains nine directly connected networks from the sub-interfaces. "
    "A packet from Admin-PC1 (192.168.10.11) to Faculty-PC1 (192.168.20.11):\n"
    "1. Arrives on GigabitEthernet0/0.10 (VLAN 10 tag).\n"
    "2. R1 looks up 192.168.20.0/24 and matches it to GigabitEthernet0/0.20.\n"
    "3. R1 forwards the packet out with VLAN 20 dot1Q tag via SW-DIST to SW-Faculty to Faculty-PC1.\n\n"
    "DHCP SERVER CONFIGURATION\n"
    "R1 runs nine DHCP pools (one per VLAN). Key parameters:\n"
    "network: VLAN subnet and mask; default-router: VLAN gateway sub-interface IP; "
    "dns-server: 192.168.10.100 (SRV1) for internal VLANs; 8.8.8.8 for Guest VLAN 90.\n\n"
    "NAT OVERLOAD (PAT)\n"
    "R1 performs Port Address Translation for all internal hosts:\n"
    "  access-list 1 permit 192.168.0.0 0.0.255.255\n"
    "  ip nat inside source list 1 interface GigabitEthernet0/1 overload\n"
    "All 52 devices share R1's single ISP-assigned IP for internet access. NAT also acts as a "
    "rudimentary firewall by blocking unsolicited inbound connections.\n\n"
    "GENERALIZED FORWARDING AND SDN (Conceptual)\n"
    "Cisco IOS ACLs implement a match-action model analogous to SDN flow rules:\n"
    "Match: src 192.168.30.0/24, dst 192.168.10.0/24 -> Action: deny (drop)\n"
    "This is conceptually equivalent to an OpenFlow rule installed in a software-defined switch.\n\n"
    "ROUTING ALGORITHMS\n"
    "The single-router design uses only connected routes. For a multi-router campus extension, "
    "OSPF (Link State Routing) would be appropriate - it converges faster than RIP (Distance Vector) "
    "and scales to hundreds of routers. Dijkstra's shortest-path algorithm underlies OSPF's route "
    "computation. RIP uses Bellman-Ford but suffers from slow convergence and count-to-infinity.\n\n"
    "IPv6 CONSIDERATION\n"
    "A future dual-stack upgrade would assign 2001:db8:VLAN::/48 prefixes per department, "
    "with R1 performing OSPFv3-based IPv6 routing. The 128-bit IPv6 address space eliminates "
    "the need for NAT, restoring end-to-end IP transparency."
)

MODULE4 = (
    "LINK LAYER SERVICES IN LSL UNIVERSITY\n"
    "Eight Cisco 2960-24TT switches provide the following link-layer services:\n"
    "Framing: Ethernet II frames (preamble, MAC src/dst, EtherType, payload, FCS).\n"
    "MAC Addressing: 48-bit MAC addresses uniquely identify every NIC. Switches populate MAC "
    "tables by inspecting source MAC on arrival and forward frames to the correct port.\n"
    "Error Detection: CRC-32 (4-byte Frame Check Sequence) detects corrupted frames, which are silently discarded.\n"
    "Full-Duplex: All switch ports operate in full-duplex mode, eliminating collisions entirely.\n\n"
    "ERROR DETECTION AND CORRECTION TECHNIQUES\n"
    "CRC (Cyclic Redundancy Check) - Ethernet FCS: detects single-burst errors up to 32 bits.\n"
    "IP Header Checksum: detects bit errors in the IP header (one's complement sum).\n"
    "TCP Checksum: detects errors in TCP header and payload, triggering retransmission.\n"
    "Parity Bits: used in RAM/storage; relevant to data integrity of file transfers via FTP on SRV2.\n\n"
    "MULTIPLE ACCESS PROTOCOLS\n"
    "Wired Ethernet (CSMA/CD): In the LSL wired network, full-duplex point-to-point switched "
    "links mean CSMA/CD is inactive - each switch port is a dedicated collision domain with no "
    "contention. This is why switched Ethernet replaced hubs.\n"
    "Wireless (CSMA/CA with RTS/CTS): The four WRT300N APs use 802.11 CSMA/CA. Before "
    "transmitting, a wireless client senses the channel. If idle, it waits a DIFS interval plus "
    "random backoff before transmitting. RTS/CTS frames reserve the channel to address "
    "the hidden-terminal problem (e.g., Laptop1 and Laptop2 sharing AP1).\n\n"
    "SWITCHED LOCAL AREA NETWORKS AND VLANs\n"
    "The LSL University network implements 802.1Q VLANs to segment the physical network into "
    "nine logical broadcast domains.\n"
    "Access Ports (end devices): Carry untagged frames in their VLAN.\n"
    "  interface range FastEthernet0/1-5\n"
    "   switchport mode access\n"
    "   switchport access vlan 10\n"
    "Trunk Ports (switch-to-switch, switch-to-router): Carry 802.1Q tagged frames for multiple VLANs.\n"
    "  interface GigabitEthernet0/1\n"
    "   switchport mode trunk\n"
    "   switchport trunk allowed vlan 10,20,30,40,50,60,70,80,90\n"
    "VLAN pruning: Each access switch trunk carries only its assigned VLAN(s), reducing "
    "unnecessary tagged traffic on links.\n\n"
    "Spanning Tree Protocol (STP - IEEE 802.1D):\n"
    "All switches run STP by default to prevent Layer-2 loops. STP transitions ports through "
    "Listening, Learning, and Forwarding states (30 sec total). In the LSL topology, all access "
    "switches have only one uplink to SW-DIST, so every link remains in forwarding state after convergence.\n\n"
    "LINK VIRTUALIZATION\n"
    "The ROAS design on R1 is a prime example of link virtualization: one physical GigabitEthernet0/0 "
    "interface is divided into nine logical sub-interfaces using 802.1Q encapsulation. Each sub-interface "
    "behaves as a separate Layer-3 interface with its own IP address.\n\n"
    "DATA CENTER NETWORKING CONCEPTS\n"
    "The LSL two-tier switch hierarchy (distribution + access) mirrors the access-aggregation layers "
    "in small data centres. SRV1 and SRV2 co-located on SW-Admin VLAN 10 emulate server racks "
    "connected to a top-of-rack switch. The centralised router (R1) analogises a data centre "
    "core router providing connectivity between server VLANs and client VLANs. Future scale-out "
    "could employ ECMP routing and link aggregation (LACP) on the backbone."
)

MODULE5 = (
    "PRINCIPLES OF CRYPTOGRAPHY APPLIED IN LSL UNIVERSITY\n\n"
    "Symmetric Encryption - WPA2/AES on All Access Points:\n"
    "All four APs (AP1-AP4) use WPA2-Personal with AES (Advanced Encryption Standard, 128-bit) "
    "to encrypt wireless frames. WPA2 employs the 4-Way Handshake to derive a Pairwise Transient Key "
    "(PTK) from the Pre-Shared Key (PSK) and random nonces (ANonce, SNonce). This ensures:\n"
    "Confidentiality: Frames are unreadable to passive eavesdroppers.\n"
    "Integrity: AES-CCMP includes a Message Integrity Code (MIC) on each frame.\n"
    "AP credentials: LSLstudent2026, LSLhostel2026, LSLlibrary2026, LSLguest2026.\n\n"
    "Hashed Passwords - Enable Secret:\n"
    "  enable secret lsl@admin2026\n"
    "Cisco IOS stores this as an MD5 hash (type 5), preventing plaintext exposure in show running-config. "
    "service password-encryption applies a Vigenere cipher (type 7) to all other passwords.\n\n"
    "MESSAGE INTEGRITY AND DIGITAL SIGNATURES (Conceptual Extension)\n"
    "In a production LSL deployment:\n"
    "HTTPS (TLS 1.3): SRV1's web server would use a digital certificate (X.509) signed by a CA. "
    "RSA/ECDSA digital signatures authenticate the server; AES-GCM encrypts data with HMAC integrity.\n"
    "SSH v2: VTY lines would use RSA host keys (2048-bit) for device authentication, replacing "
    "password-based Telnet. Diffie-Hellman key exchange would establish shared session keys.\n"
    "File Integrity: FTP on SRV2 would be replaced by SFTP for encrypted, integrity-protected transfers.\n\n"
    "ENDPOINT AUTHENTICATION\n"
    "Console authentication: Password 'console123' on line console 0 (all switches and R1).\n"
    "VTY (Telnet) auth: Password 'remote123' on line vty 0 4.\n"
    "MOTD banner on R1: Legal notice - 'Authorized Access Only'.\n"
    "DHCP implicit auth: Only devices on authorised access ports receive VLAN leases.\n\n"
    "ACCESS CONTROL LISTS - NETWORK LAYER SECURITY\n"
    "Extended IP ACLs applied inbound on router sub-interfaces:\n\n"
    "ACL ADMIN-PROTECT (on GigabitEthernet0/0.10):\n"
    "  deny ip 192.168.30.0 0.0.0.255 192.168.10.0 0.0.0.255  (Block Lab to Admin)\n"
    "  deny ip 192.168.40.0 0.0.0.255 192.168.10.0 0.0.0.255  (Block Hostel to Admin)\n"
    "  deny ip 192.168.90.0 0.0.0.255 192.168.10.0 0.0.0.255  (Block Guest to Admin)\n"
    "  permit ip any any\n\n"
    "ACL LAB-RESTRICT (on GigabitEthernet0/0.30):\n"
    "  deny ip 192.168.30.0 0.0.0.255 192.168.10.0 0.0.0.255\n"
    "  permit ip any any\n\n"
    "ACL HOSTEL-RESTRICT (on GigabitEthernet0/0.40):\n"
    "  deny ip 192.168.40.0 0.0.0.255 192.168.10.0 0.0.0.255\n"
    "  permit ip any any\n\n"
    "ACL GUEST-ISOLATE (on GigabitEthernet0/0.90):\n"
    "  deny ip 192.168.90.0 0.0.0.255 192.168.0.0 0.0.255.255  (Block Guest to all internal)\n"
    "  permit ip 192.168.90.0 0.0.0.255 any                     (Allow Guest to Internet)\n\n"
    "OPERATIONAL SECURITY\n"
    "VLAN segmentation limits ARP spoofing and DHCP starvation blast radius.\n"
    "NAT as firewall: PAT hides internal IPs; unsolicited inbound internet connections are blocked.\n"
    "Port security (recommended): Cisco 2960 port security (max MAC per port + violation shutdown) "
    "prevents MAC flooding attacks (switch table exhaustion).\n"
    "Physical security: Console passwords prevent CLI access via direct physical connection.\n"
    "Securing TCP Connections: In production, TLS tunnels (HTTPS, FTPS) would encrypt all "
    "application data in transit across VLANs and over the internet."
)

MODULE6 = (
    "WIRELESS LINKS AND NETWORK CHARACTERISTICS IN LSL UNIVERSITY\n"
    "The LSL campus deploys four WRT300N APs (802.11b/g/n) in infrastructure (BSS) mode. "
    "Key wireless link characteristics affecting the design:\n"
    "Shared RF medium: Multiple clients share one channel, requiring CSMA/CA.\n"
    "Signal attenuation: AP placement near each department switch ensures adequate signal strength.\n"
    "Security exposure: Frames broadcast in open space, so WPA2-AES is mandatory on all APs.\n"
    "Hidden terminal: RTS/CTS resolves this (e.g., Laptop1 and Laptop2 associated with AP1 "
    "cannot hear each other directly).\n"
    "Half-duplex wireless: 802.11 cannot transmit and receive simultaneously on the same channel.\n\n"
    "WiFi 802.11 WIRELESS LANs - AP DEPLOYMENT\n\n"
    "AP1 - LSL_Students (attached to SW-Lab, Fa0/6, access VLAN 30):\n"
    "SSID: LSL_Students | Auth: WPA2-PSK | Key: LSLstudent2026 | Clients: Laptop1, Laptop2.\n"
    "Laptop1 and Laptop2 receive 192.168.30.x addresses via DHCP from R1's LAB pool.\n\n"
    "AP2 - LSL_Hostel (attached to SW-Hostel, Fa0/6, access VLAN 50):\n"
    "SSID: LSL_Hostel | Auth: WPA2-PSK | Key: LSLhostel2026 | Client: Laptop3.\n"
    "Laptop3 receives 192.168.50.x via DHCP from R1's HOSTEL-WIFI pool.\n\n"
    "AP3 - LSL_Library (attached to SW-Library, Fa0/6, access VLAN 60):\n"
    "SSID: LSL_Library | Auth: WPA2-PSK | Key: LSLlibrary2026.\n"
    "Library visitors receive 192.168.60.x via DHCP.\n\n"
    "AP4 - LSL_Guest (attached to SW-DIST, Fa0/8, access VLAN 90 - Isolated):\n"
    "SSID: LSL_Guest | Auth: WPA2-PSK | Key: LSLguest2026.\n"
    "GUEST-ISOLATE ACL: Guests can only access the internet (via NAT), not internal resources.\n"
    "DNS for guests: 8.8.8.8 (Google Public DNS) - not internal SRV1.\n\n"
    "WIRELESS CLIENT CONFIGURATION IN PACKET TRACER\n"
    "1. Power off laptop, remove Ethernet NIC, install WPC300N wireless NIC, power on.\n"
    "2. Desktop, Wireless Network, select SSID, enter WPA2 passphrase, Connect.\n"
    "3. Desktop, IP Configuration, DHCP, receive IP automatically from VLAN pool.\n\n"
    "CELLULAR NETWORKS 4G/5G - CONCEPTUAL ALIGNMENT\n"
    "The Cloud-PT ISP device models the PDN-GW (Packet Data Network Gateway) in a 4G EPC.\n"
    "R1's NAT overload mirrors CGNAT used by mobile operators for large-scale address translation.\n"
    "LSL VLAN segmentation aligns with 5G network slicing: each VLAN provides an isolated "
    "quality-of-service and security context, similar to a 5G network slice.\n"
    "OFDMA (used in 5G/LTE) and MU-MIMO (802.11ac/ax) extend the multiple access concepts "
    "demonstrated by AP CSMA/CA in the current 802.11b/g/n simulation.\n\n"
    "SECURING WIRELESS LANs\n"
    "WPA2-AES on all APs: 128-bit AES-CCMP encryption plus MIC on every wireless frame.\n"
    "Separate SSIDs per VLAN: Prevents cross-department wireless access.\n"
    "Guest isolation via VLAN 90 and ACL: BYOD/visitor devices cannot access internal resources.\n"
    "Client isolation (recommended): Enable AP-side client isolation to prevent wireless clients "
    "from communicating peer-to-peer within the same SSID.\n"
    "802.1X Enterprise Authentication (recommended): Replace PSK with RADIUS-backed per-user "
    "credentials (EAP-PEAP/EAP-TLS) for audit trails and individual revocation.\n\n"
    "MOBILITY MANAGEMENT\n"
    "In the current Packet Tracer simulation, wireless clients are statically associated with "
    "their assigned AP. In a production deployment:\n"
    "802.11r (Fast BSS Transition): Enables seamless roaming between APs without full re-authentication.\n"
    "Cisco WLC (Wireless LAN Controller): Centralises AP management, enables roaming handoff, "
    "configures DFS channels, and enforces uniform security policies.\n"
    "Inter-VLAN mobility: 802.1X with dynamic VLAN assignment (via RADIUS) would assign the "
    "correct VLAN to a roaming user based on identity, not physical AP location."
)

CONCLUSION = (
    "SUMMARY OF THE PROJECT\n"
    "The LSL University Smart College Network successfully designs and simulates a complete "
    "multi-department campus infrastructure in Cisco Packet Tracer:\n"
    "52 devices: 1 core router, 1 distribution switch, 7 access switches, 2 servers, "
    "4 APs, 3 wireless laptops, 31 wired PCs, 1 cloud (ISP).\n"
    "9 VLANs providing full segmentation of Admin, Faculty, Lab, Hostel, Library, IT, "
    "Management, and Guest traffic.\n"
    "Centralised DHCP on R1 with per-VLAN pools; excluded ranges for static infrastructure IPs.\n"
    "Router-on-a-Stick inter-VLAN routing via 9 dot1Q sub-interfaces on GigabitEthernet0/0.\n"
    "DNS, HTTP, and FTP services on dedicated servers (SRV1, SRV2).\n"
    "4 Extended ACLs enforcing zero-trust policies between sensitive VLANs.\n"
    "WPA2-AES wireless security with department-specific SSIDs and guest isolation.\n"
    "NAT overload providing shared internet access for all internal hosts.\n\n"
    "ACHIEVEMENTS\n"
    "Successfully demonstrates all six course modules in a single integrated project.\n"
    "Hierarchical three-tier topology improves scalability and fault isolation.\n"
    "Guest VLAN complete isolation prevents data breaches from external users.\n"
    "DHCP auto-configuration eliminates manual IP management overhead.\n"
    "Modular VLAN design allows new departments to be added without topology redesign.\n\n"
    "LIMITATIONS\n"
    "Packet Tracer does not simulate full TLS, SSH, or IPsec cryptographic protocols.\n"
    "WRT300N APs do not support seamless roaming or 802.11ac/ax in Packet Tracer.\n"
    "Single router (R1) is a single point of failure; no redundancy or failover configured.\n"
    "No dynamic routing protocol; multi-site extension would require manual static routes.\n"
    "Port security and 802.1X authentication are not configured in the current simulation.\n\n"
    "FUTURE ENHANCEMENTS\n"
    "1. Redundancy: Secondary router with HSRP for gateway failover.\n"
    "2. Dynamic Routing: OSPF for automatic route discovery across multiple buildings/routers.\n"
    "3. IPv6 dual-stack: Assign 2001:db8:VLAN::/48 per department; OSPFv3 routing.\n"
    "4. Wireless Controller: Cisco WLC for centralised AP management, 802.11r roaming, "
    "802.1X enterprise authentication.\n"
    "5. Firewall/IDS: Cisco ASA for stateful inspection and intrusion detection/prevention.\n"
    "6. QoS: Prioritise voice/video over bulk data to maintain quality for e-learning platforms.\n"
    "7. Network Monitoring: SNMP and syslog on all devices; NMS for centralised alerts.\n"
    "8. STP Optimisation: PortFast and BPDU Guard on all access ports to improve convergence."
)

REFERENCES = "\n".join([
    "[1]  James F. Kurose and Keith W. Ross. (2021). Computer Networking: A Top-Down Approach. 8th Edition. Pearson. ISBN: 978-1292405469.",
    "[2]  Behrouz A. Forouzan. (2017). Data Communications and Networking. 5th Edition. McGraw-Hill Higher Education. ISBN: 978-1259064753.",
    "[3]  William Stallings. Data and Computer Communications. 8th Edition. Pearson. 2006. ISBN: 978-1425982027.",
    "[4]  Tanenbaum, A. S., Feamster, N. (2019). Computer Networks. Pearson Education. ISBN: 9780135408001.",
    "[5]  Howser, G. (2019). Computer Networks and the Internet: A Hands-On Approach. Springer International Publishing. ISBN: 9783030344962.",
    "[6]  Peterson, L. L., Davie, B. S. (2011). Computer Networks: A Systems Approach. Morgan Kaufmann. ISBN: 9780123850607.",
    "[7]  Cisco Systems. (2023). Cisco Packet Tracer Student Guide. Cisco Networking Academy.",
    "[8]  Cisco Systems. (2023). Cisco IOS IP Addressing Services Configuration Guide. Cisco Press.",
    "[9]  Cisco Systems. (2022). Cisco Catalyst 2960 Series Switches Configuration Guide. Cisco Press.",
    "[10] IEEE 802.11-2020. IEEE Standard for Information Technology - Local and Metropolitan Area Networks. IEEE.",
    "[11] RFC 2131 - Dynamic Host Configuration Protocol. IETF. March 1997.",
    "[12] RFC 1918 - Address Allocation for Private Internets. IETF. February 1996.",
    "[13] RFC 3022 - Traditional IP Network Address Translator. IETF. January 2001.",
])

APPENDIX = (
    "APPENDIX A: COMPLETE DEVICE INVENTORY\n\n"
    "Device          Model            Role                          IP / VLAN\n"
    "R1              Cisco 2911       Core Router (ROAS+DHCP+NAT)   Gi0/0.10-90, Gi0/1 (ISP)\n"
    "SW-DIST         Cisco 2960-24TT  Distribution Switch           All VLANs trunk hub\n"
    "SW-Admin        Cisco 2960-24TT  Admin Access Switch           VLAN 10\n"
    "SW-Faculty      Cisco 2960-24TT  Faculty Access Switch         VLAN 20\n"
    "SW-Lab          Cisco 2960-24TT  Lab Access Switch             VLAN 30\n"
    "SW-Hostel       Cisco 2960-24TT  Hostel Access Switch          VLAN 40, 50\n"
    "SW-Library      Cisco 2960-24TT  Library Access Switch         VLAN 60\n"
    "SW-IT           Cisco 2960-24TT  IT Dept Access Switch         VLAN 70\n"
    "SW-Mgmt         Cisco 2960-24TT  Management Access Switch      VLAN 80\n"
    "SRV1            Server-PT        DNS + HTTP Server             192.168.10.100\n"
    "SRV2            Server-PT        FTP File Server               192.168.10.101\n"
    "AP1             WRT300N          Students WiFi                 LSL_Students (VLAN 30)\n"
    "AP2             WRT300N          Hostel WiFi                   LSL_Hostel (VLAN 50)\n"
    "AP3             WRT300N          Library WiFi                  LSL_Library (VLAN 60)\n"
    "AP4             WRT300N          Guest WiFi (Isolated)         LSL_Guest (VLAN 90)\n"
    "Admin-PC1-5     PC-PT            Admin Workstations            192.168.10.11-15 (DHCP)\n"
    "Faculty-PC1-5   PC-PT            Faculty Workstations          192.168.20.11-15 (DHCP)\n"
    "Lab-PC1-5       PC-PT            Student Lab PCs               192.168.30.11-15 (DHCP)\n"
    "Hostel-PC1-5    PC-PT            Hostel PCs                    192.168.40.11-15 (DHCP)\n"
    "Library-PC1-5   PC-PT            Library PCs                   192.168.60.11-15 (DHCP)\n"
    "IT-PC1-5        PC-PT            IT Dept PCs                   192.168.70.11-15 (DHCP)\n"
    "Mgmt-PC1-3      PC-PT            Management PCs                192.168.80.11-13 (DHCP)\n"
    "Laptop1-2       Laptop-PT        Student Wireless Clients      DHCP (VLAN 30)\n"
    "Laptop3         Laptop-PT        Hostel Wireless Client        DHCP (VLAN 50)\n"
    "Cloud           Cloud-PT         ISP / Internet Simulation     External\n\n"
    "APPENDIX B: VLAN AND SUBNET SUMMARY\n\n"
    "VLAN  Name        Subnet             Gateway          DNS              ACL\n"
    "10    Admin       192.168.10.0/24    192.168.10.1     192.168.10.100   ADMIN-PROTECT\n"
    "20    Faculty     192.168.20.0/24    192.168.20.1     192.168.10.100   None\n"
    "30    Lab         192.168.30.0/24    192.168.30.1     192.168.10.100   LAB-RESTRICT\n"
    "40    Hostel      192.168.40.0/24    192.168.40.1     192.168.10.100   HOSTEL-RESTRICT\n"
    "50    HostelWiFi  192.168.50.0/24    192.168.50.1     192.168.10.100   None\n"
    "60    Library     192.168.60.0/24    192.168.60.1     192.168.10.100   None\n"
    "70    IT-Dept     192.168.70.0/24    192.168.70.1     192.168.10.100   None\n"
    "80    Management  192.168.80.0/24    192.168.80.1     192.168.10.100   None\n"
    "90    GuestWiFi   192.168.90.0/24    192.168.90.1     8.8.8.8          GUEST-ISOLATE\n\n"
    "APPENDIX C: CONNECTIVITY TEST RESULTS\n\n"
    "Test  Source        Destination       Expected Result  Module Verified\n"
    "1     Admin-PC1     Faculty-PC1       REPLY            Inter-VLAN Routing (M3)\n"
    "2     Admin-PC1     Library-PC1       REPLY            Inter-VLAN Routing (M3)\n"
    "3     Lab-PC1       Admin-PC1         TIMEOUT/BLOCK    ACL Security (M5)\n"
    "4     Hostel-PC1    Admin-PC1         TIMEOUT/BLOCK    ACL Security (M5)\n"
    "5     Guest Laptop  Admin-PC1         TIMEOUT/BLOCK    Guest Isolation (M5/M6)\n"
    "6     Faculty-PC1   Hostel-PC1        REPLY            Inter-VLAN Routing (M3)\n"
    "7     IT-PC1        Faculty-PC1       REPLY            Inter-VLAN Routing (M3)\n"
    "8     Mgmt-PC1      Admin-PC1         REPLY            Management Access (M3)\n"
    "9     Faculty-PC1   SRV1 (10.100)     REPLY            DNS/HTTP Server (M2)\n"
    "10    Admin-PC1     SRV2 (10.101)     REPLY            FTP Server (M2)\n"
    "11    Any PC        ipconfig          DHCP IP assigned DHCP Service (M3)\n"
    "12    Admin-PC1     http://10.100     Web page loads   HTTP/DNS (M2)\n"
    "13    Laptop1       Lab-PC1 (30.11)   REPLY            WiFi connectivity (M6)"
)

# ── precise index map (from debug run) ───────────────────────────────────────
# title: 19, student/team: 9, team_name: 29
# abstract placeholder: 54
# M1 placeholder: 71, M2: 82, M3: 95, M4: 110, M5: 121, M6: 145
# conclusion: 156, references: 167, appendix: 179
# reg: 184, name: 185

fill(19, TITLE,    bold=True, size=18, align=WD_ALIGN_PARAGRAPH.CENTER)
fill(9,  STUDENT,  bold=True, size=14, align=WD_ALIGN_PARAGRAPH.CENTER)
fill(29, "Lebi Raja A  (Reg.No: 2347272)", bold=True, size=16, align=WD_ALIGN_PARAGRAPH.CENTER)

fill(54, ABSTRACT,   size=12)
fill(55, "",         size=12)   # clear font annotation

fill(71, MODULE1,    size=12)
fill(72, "",         size=12)
fill(73, "",         size=12)

fill(82, MODULE2,    size=12)
fill(83, "",         size=12)
fill(84, "",         size=12)

fill(95, MODULE3,    size=12)
fill(96, "",         size=12)
fill(97, "",         size=12)

fill(110, MODULE4,   size=12)
fill(111, "",        size=12)
fill(112, "",        size=12)

fill(121, MODULE5,   size=12)
fill(122, "",        size=12)
fill(123, "",        size=12)

fill(145, MODULE6,   size=12)
fill(146, "",        size=12)
fill(147, "",        size=12)

fill(156, CONCLUSION, size=12)
fill(157, "",         size=12)
fill(158, "",         size=12)

fill(167, REFERENCES, size=12)
fill(168, "",         size=12)
fill(169, "",         size=12)

fill(179, APPENDIX,   size=12)
fill(180, "",         size=12)
fill(181, "",         size=12)

fill(184, "Reg.No : 2347272",          size=12)
fill(185, "Name: Lebi Raja A",         size=12)

# ── save ─────────────────────────────────────────────────────────────────────
out = "teplate/23DC2008_iii_IA_report_LSL_FILLED.docx"
doc.save(out)
print(f"Done. Saved to: {out}")
