# Project Structure Overview

```
hotspot_monitor/
│
├── NETWORK SNIFFER (Main Tool)
│   ├── sniffer_cli.py              ⭐ START HERE - Interactive menu
│   ├── network_sniffer.py          Core packet capture engine
│   └── security_dashboard.py       Reporting & visualization
│
├── DOCUMENTATION
│   ├── SETUP.md                    Setup instructions
│   ├── SNIFFER_README.md           Complete documentation
│   ├── QUICKSTART.py               Code examples & tutorials
│   └── PROJECT_STRUCTURE.md        This file
│
├── HOTSPOT CREATION (Optional)
│   ├── main.py                     Create/manage hotspot
│   ├── hotspot.py                  Hotspot logic
│   ├── traffic_monitor.py          Packet capture
│   ├── traffic_logger.py           JSON logging
│   └── README.md                   Hotspot docs
│
├── DEPENDENCIES
│   └── requirements.txt            Python packages
│
└── OUTPUT
    └── traffic_logs/               JSON log files
        └── traffic_log_YYYYMMDD_HHMMSS.json

```


## Module Breakdown

### 🎯 MAIN ENTRY POINT: sniffer_cli.py
```
WHAT: Interactive command-line interface for network monitoring
WHO: You - the computer shop owner
WHY: Easy-to-use menu system without coding
HOW: python sniffer_cli.py

Features:
  • Menu-driven interface
  • Real-time dashboard
  • Device inspection
  • Report generation
  • Security alerts
```

### 🔍 CORE ENGINE: network_sniffer.py
```
WHAT: Real-time packet capture and analysis
WHO: Security professionals, network admins
WHY: Deep traffic analysis and monitoring
HOW: from network_sniffer import NetworkSniffer

Classes:
  • NetworkActivity - Per-device tracking
  • NetworkSniffer - Main sniffer engine

Features:
  • Packet sniffing
  • DNS query logging
  • HTTP request tracking
  • Port scan detection
  • Threat detection
  • Bandwidth measurement
```

### 📊 DASHBOARD: security_dashboard.py
```
WHAT: Formatted output & reporting
WHO: Report consumers
WHY: Human-readable results
HOW: from security_dashboard import SecurityDashboard

Methods:
  • print_simple_dashboard()
  • display_device_details()
  • print_all_devices()
  • print_security_report()
  • print_bandwidth_report()
```

### 🔌 HOTSPOT: main.py, hotspot.py, traffic_monitor.py
```
WHAT: Create Windows Mobile Hotspot + monitoring
WHO: Those who need to create a hotspot
WHY: Combined hotspot creation + monitoring
HOW: python main.py

Note: Separate from the sniffer module
Can be used together or independently
```


## How the Sniffer Works

### Data Flow:
```
1. Start sniffer
   ↓
2. Listen to network packets
   ↓
3. Process each packet
   ├─ Extract source/dest IP
   ├─ Extract DNS queries
   ├─ Extract HTTP requests
   ├─ Track bandwidth
   └─ Detect suspicious activity
   ↓
4. Store in device objects
   ↓
5. Display via dashboard
   └─ Real-time stats
   └─ Device details
   └─ Security reports
   └─ Bandwidth charts
```

### Key Data Points Captured:

**Per Packet:**
- Source IP/MAC
- Destination IP/MAC
- Packet size
- Protocol (TCP/UDP/ICMP)
- Port numbers
- Raw payload (if available)

**Aggregated Per Device:**
- Total bytes in/out
- Total packets in/out
- All DNS domains queried
- All HTTP hosts visited
- All ports connected to
- Connection patterns
- Suspicious behaviors

**Network-Wide:**
- Device count
- Total bandwidth
- Protocol breakdown
- Top destinations
- Security threats


## Usage Scenarios for Computer Shop

### Scenario 1: Detect Bandwidth Hogs
```
1. Run: python sniffer_cli.py
2. Start sniffer (option 1)
3. Wait 1-2 minutes
4. View bandwidth report (option 6)
5. See who's using most bandwidth
6. Check what they're doing
```

### Scenario 2: Monitor Specific User
```
1. Start sniffer
2. Let run for 5-10 minutes
3. List all devices (option 3)
4. Select a device IP
5. View device details (option 4)
6. See all their activity:
   - Websites visited
   - Downloads
   - Bandwidth used
   - Connection patterns
```

### Scenario 3: Detect Malware
```
1. Start sniffer
2. Run security report (option 5)
3. Check for suspicious devices
4. Look for:
   - Connections to backdoor ports
   - Port scanning activity
   - Unusual traffic patterns
   - DNS anomalies
```

### Scenario 4: Investigate Incident
```
1. Export JSON logs
2. Review for specific device
3. See timeline of:
   - Sites visited
   - Traffic volume
   - Connection attempts
   - Suspicious activities
4. Generate report for management
```


## Installation Quick Reference

```bash
# 1. Install Python packages
pip install -r requirements.txt

# 2. Run as Administrator (Windows)
# Right-click Command Prompt → Run as Administrator

# 3. Start the sniffer
python sniffer_cli.py

# Done! Follow menu prompts
```


## Key Files Explained

| File | Purpose | Run As |
|------|---------|--------|
| sniffer_cli.py | Main interactive tool | User |
| network_sniffer.py | Core engine | Imported |
| security_dashboard.py | Reporting | Imported |
| SNIFFER_README.md | Full documentation | Read |
| QUICKSTART.py | Code examples | Read/Run |
| SETUP.md | Installation | Read |


## Network Monitoring Capabilities Matrix

| Feature | Visibility | Coverage |
|---------|------------|----------|
| Websites visited | ✅ YES | HTTP requests only |
| Downloads | ✅ YES | Traffic analysis |
| Streaming | ✅ YES | Port & domain analysis |
| Gaming | ✅ YES | Port & protocol |
| Malware C2 | ✅ YES | Connection patterns |
| Bandwidth | ✅ YES | Byte counts |
| DNS queries | ✅ YES | All queries |
| HTTPS content | ❌ NO | Encrypted |
| VPN traffic | ❌ PARTIAL | Destination only |
| Email | ✅ PARTIAL | SMTP/POP3 only |


## Performance Profile

| Metric | Value | Notes |
|--------|-------|-------|
| Startup Time | <1 sec | Immediate |
| Capture Delay | <10ms | Realtime |
| Memory per Device | ~5KB | 200 devices = 1MB |
| CPU Usage | Low | Background processing |
| Network Impact | Minimal | Read-only monitoring |
| Max Devices | 254+ | In typical network |
| Log Size | ~1KB/100pkts | Depends on activity |


## Recommended Hardware

### Minimum:
- CPU: Any modern processor
- RAM: 2GB+
- Network: Wired or WiFi adapter
- OS: Windows 7+, Linux, macOS

### Recommended for Comp Shop:
- CPU: Dual-core+
- RAM: 4GB+
- Network: Gigabit Ethernet (wired)
- OS: Windows 10+ or Linux
- Storage: SSD for logs


## Next Steps

1. **Read SETUP.md** - Installation instructions
2. **Read QUICKSTART.py** - Code examples
3. **Run sniffer_cli.py** - Start monitoring
4. **Check SNIFFER_README.md** - Full documentation


## Common Commands Quick Reference

```python
# Python usage
from network_sniffer import NetworkSniffer
sniffer = NetworkSniffer("192.168.1.1")
sniffer.start_sniffing()
time.sleep(60)
sniffer.stop_sniffing()

# Get results
print(sniffer.get_summary())                    # Overview
print(sniffer.get_device_summary("192.168.1.100"))  # Device details
print(sniffer.get_suspicious_devices())         # Threats
print(sniffer.get_bandwidth_usage())            # Bandwidth report
print(sniffer.get_top_dns_queries())            # DNS stats
print(sniffer.get_top_http_hosts())             # HTTP stats
```


## Support Resources

- **SNIFFER_README.md** - Complete API documentation
- **QUICKSTART.py** - Code examples
- **SETUP.md** - Troubleshooting guide
- **network_sniffer.py** - Function docstrings
- **security_dashboard.py** - Output formatting


## File Organization Tips

Recommended folder structure for comp shop:
```
CompShop/
├── hotspot_monitor/          (this folder)
├── logs/                      (store JSON exports)
└── reports/                   (generated reports)
```


---

**Start with:** `python sniffer_cli.py`  
**Read First:** `SETUP.md`  
**Full Docs:** `SNIFFER_README.md`
