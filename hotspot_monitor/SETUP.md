# Network Sniffer - What's Included

## Files in This Package

### Core Sniffer Modules
- **network_sniffer.py** - Main packet capture and analysis engine
  - Real-time packet sniffing
  - Per-device traffic tracking
  - DNS query logging
  - HTTP request monitoring
  - Suspicious activity detection
  - Bandwidth per device
  - Port scan detection
  - Protocol analysis

- **security_dashboard.py** - Reporting and visualization
  - Live dashboard display
  - Device list view
  - Detailed device reports
  - Security threat reports
  - Bandwidth usage charts
  - Risk assessment display

- **sniffer_cli.py** - Interactive command-line interface
  - Menu-driven interface
  - Real-time monitoring
  - Device selection and inspection
  - Report generation
  - Easy to use

### Documentation
- **SNIFFER_README.md** - Complete documentation
- **QUICKSTART.py** - Quick start examples and tutorials
- **SETUP.md** - Installation guide (this file)

### Legacy Files (From Hotspot Module)
- hotspot.py - Create Windows Mobile Hotspot
- traffic_monitor.py - Enhanced packet capture
- traffic_logger.py - JSON logging
- main.py - Hotspot application


## Getting Started in 3 Steps

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

This installs:
- **scapy** - Packet capture and analysis
- **psutil** - System utilities

### Step 2: Run as Administrator
**Windows:** Right-click Command Prompt → "Run as Administrator"
**Linux/Mac:** Use `sudo python3 sniffer_cli.py`

### Step 3: Start Sniffing
```bash
python sniffer_cli.py
```

Choose option 1 to start capturing network traffic.


## What You Can Monitor

### For Each Connected Device:
✅ IP and MAC address
✅ Online/offline status  
✅ Bytes sent and received
✅ Packets sent and received
✅ All DNS queries (domains looked up)
✅ All HTTP requests (websites visited)
✅ TCP/UDP connections
✅ Ports used
✅ Protocol breakdown

### Network Overview:
✅ Total devices connected
✅ Total bandwidth usage
✅ Most visited websites
✅ Most queried domains
✅ Bandwidth per user
✅ Device traffic patterns

### Security Monitoring:
✅ Port scan detection
✅ Backdoor port connections (4444, 5555, 6666, 8888, 31337, etc)
✅ DNS tunneling attempts
✅ Suspicious outbound connections
✅ Protocol anomalies
✅ Devices flagged as high/medium/low risk


## Key Features for Computer Shop

### 1. Monitor User Activity
See what websites employees or customers are using:
- Which sites they visit
- Bandwidth consumption
- Time spent on activities
- Potential policy violations

### 2. Detect Threats
Automatically flag suspicious behavior:
- Malware command & control connections
- Port scanning
- Unauthorized protocols
- Suspicious ports

### 3. Bandwidth Management
Identify bandwidth hogs:
- Per-device usage statistics
- Top users report
- Streaming detection
- Download patterns

### 4. Audit Trail
Complete JSON logs for:
- Incident investigation
- User behavior analysis
- Compliance reporting
- Security breach response

### 5. Easy Reporting
Generate reports for:
- Management review
- Security incidents
- Bandwidth allocation
- User behavior patterns


## Network Requirements

### Supported Networks:
- ✅ Home routers (192.168.1.1, 192.168.0.1, etc)
- ✅ Windows Mobile Hotspot (192.168.137.1)
- ✅ Enterprise networks (10.0.0.0/8, 172.16.0.0/12)
- ✅ WiFi networks
- ✅ Wired networks

### Requirements:
- Machine must be on the same network
- Administrator/root privileges
- Network adapter (WiFi or Ethernet)
- Python 3.6+
- Scapy library


## Common Gateway IPs

| Gateway IP | Usage |
|-----------|-------|
| 192.168.1.1 | Most common home router |
| 192.168.0.1 | Some older routers |
| 10.0.0.1 | Enterprise networks |
| 192.168.137.1 | Windows Mobile Hotspot |
| 10.8.0.1 | VPN setups |

**To find your gateway:**
```bash
# Windows
ipconfig
# Look for "Default Gateway"

# Linux/Mac
netstat -nr | grep default
# or
route -n | grep default
```


## Security Considerations

### What's Captured:
- Unencrypted traffic (HTTP, DNS, FTP, etc)
- Traffic metadata (IPs, ports, domains)
- Connection patterns
- Behavioral data

### What's NOT Captured:
- HTTPS content (encrypted)
- VPN traffic content (encrypted)
- SSH/TLS encrypted data
- File contents from encrypted transfers

### Legal Considerations:
⚠️ **IMPORTANT**: Network monitoring may be regulated by law.

Use only:
- On networks you own
- With proper authorization
- In compliance with local laws
- With appropriate user notifications

Check local regulations and consult legal counsel if unsure.


## Troubleshooting

### Issue: "No administrator privileges"
**Fix:** Run as Administrator (right-click command prompt)

### Issue: "No devices detected"
**Fix:** 
1. Let sniffer run for 10+ seconds
2. Verify devices are actually online
3. Check gateway IP is correct
4. Ensure you're on the same network

### Issue: "Scapy not installed"
**Fix:** `pip install scapy`

### Issue: "Wrong gateway IP"
**Fix:** Run `ipconfig` and look for "Default Gateway"

### Issue: "Getting zero bytes"
**Fix:**
- Let sniffer run longer (30+ seconds)
- Have devices generate some traffic
- Check your network interface is correct


## Performance Tips

### For Best Results:
1. Run during peak network usage
2. Let sniffer run for at least 30 seconds
3. Keep sniffer and monitoring machine on wired connection
4. Don't run heavy apps on monitoring machine
5. Check JSON logs periodically

### Managing Resources:
- Close old JSON log files (auto-archives)
- Monitor RAM usage if running long-term
- Run on decent PC (not Raspberry Pi)
- Consider dedicated monitoring PC for 24/7


## Output Locations

### JSON Logs:
Located in `traffic_logs/` folder
Format: `traffic_log_YYYYMMDD_HHMMSS.json`

Contains:
- All device activity
- DNS queries
- HTTP requests
- Bandwidth usage
- Suspicious activities
- Timestamps for all events

### Console Output:
Real-time display of:
- Live dashboard
- Device lists
- Security alerts
- Bandwidth statistics


## Next Steps

1. **Install**: `pip install -r requirements.txt`
2. **Run**: `python sniffer_cli.py`
3. **Start sniffing**: Select option 1
4. **View results**: Use dashboard and reports
5. **Export logs**: Check traffic_logs folder


## Support & Resources

### Documentation Files:
- SNIFFER_README.md - Complete reference
- QUICKSTART.py - Code examples
- This file (SETUP.md) - Getting started

### Getting Help:
1. Check SNIFFER_README.md for detailed docs
2. Review QUICKSTART.py examples
3. Check JSON logs for detailed diagnostics
4. Verify you're running as Administrator


## Additional Modules (Optional)

The package also includes hotspot creation:
- Create Windows Mobile Hotspot
- Monitor hotspot traffic
- Log hotspot sessions
- See hotspot.py for details

This is separate from the sniffer module.


---

**You're all set!** Run `python sniffer_cli.py` to start monitoring your network.
