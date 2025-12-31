# Network Sniffer - Complete Index

## 🚀 QUICK START (5 minutes)

1. **Install**: `pip install -r requirements.txt`
2. **Run**: `python sniffer_cli.py` (as Administrator)
3. **Start Sniffing**: Select option 1 in menu
4. **View Results**: Use dashboard and reports

---

## 📁 FILE GUIDE

### 🎯 START HERE
| File | Purpose | Read Time |
|------|---------|-----------|
| **SETUP.md** | Setup & troubleshooting | 5 min |
| **sniffer_cli.py** | Run this file | - |

### 📚 DOCUMENTATION
| File | Purpose | Read Time |
|------|---------|-----------|
| **SNIFFER_README.md** | Complete documentation | 15 min |
| **QUICKSTART.py** | Code examples | 10 min |
| **PROJECT_STRUCTURE.md** | How everything works | 10 min |
| **INDEX.md** | This file | 5 min |

### ⚙️ CORE MODULES
| File | Purpose | When to Use |
|------|---------|------------|
| **network_sniffer.py** | Main sniffer | Required |
| **security_dashboard.py** | Reporting | Required |
| **sniffer_cli.py** | Menu interface | Most users |

### 🔧 OPTIONAL MODULES
| File | Purpose | When to Use |
|------|---------|------------|
| **hotspot.py** | Create hotspot | If you need hotspot |
| **main.py** | Hotspot + monitor | If you need hotspot |
| **traffic_monitor.py** | Packet capture v2 | Advanced users |
| **traffic_logger.py** | JSON logging v2 | Advanced users |

---

## 🎯 WHAT CAN YOU DO?

### Monitor What People Are Doing:
✅ See websites visited (HTTP requests)
✅ See domains looked up (DNS queries)
✅ See bandwidth per user
✅ See what apps are running (by port/protocol)
✅ See download/upload activity
✅ See connection patterns

### Detect Threats:
✅ Malware attempting to call home
✅ Port scanning attacks
✅ Suspicious backdoor connections
✅ DNS tunneling attempts
✅ Protocol anomalies
✅ Bandwidth anomalies

### Generate Reports:
✅ Live dashboard
✅ Device list with status
✅ Detailed device activity
✅ Security threat report
✅ Bandwidth usage breakdown
✅ JSON export for compliance

---

## 🔧 INSTALLATION CHECKLIST

- [ ] Python 3.6+ installed
- [ ] In hotspot_monitor directory
- [ ] Run: `pip install -r requirements.txt`
- [ ] Verify scapy installed: `pip list | grep scapy`
- [ ] Running as Administrator
- [ ] Correct gateway IP identified

---

## 📊 USAGE BY ROLE

### Computer Shop Owner
```
1. Run sniffer_cli.py
2. Start sniffing (option 1)
3. Monitor bandwidth (option 6)
4. Check for malware (option 5)
5. Investigate issues (option 4)
```

### Network Administrator
```python
from network_sniffer import NetworkSniffer
sniffer = NetworkSniffer("192.168.1.1")
sniffer.start_sniffing()
# Get stats for billing/monitoring
stats = sniffer.get_bandwidth_usage()
sniffer.stop_sniffing()
```

### Security Professional
```python
# Detailed threat analysis
sniffer.start_sniffing()
threats = sniffer.get_suspicious_devices()
for device in threats:
    details = sniffer.get_device_summary(device['ip'])
    # Investigate
```

### IT Support Staff
```
Use sniffer_cli.py menu:
1. List devices
2. Check specific user's activity
3. See if they're doing legitimate work
4. Identify connectivity issues
```

---

## 🔍 COMMON QUESTIONS

### Q: How do I find my router IP?
**A:** Run `ipconfig` in Command Prompt, look for "Default Gateway"

### Q: What if I don't know my gateway?
**A:** Try common defaults:
- 192.168.1.1 (most common)
- 192.168.0.1
- 10.0.0.1

### Q: Why can't I see HTTPS content?
**A:** It's encrypted. You can see domains but not page content.

### Q: Why can't I see VPN traffic details?
**A:** VPN encrypts everything. You only see it goes to VPN server.

### Q: Can I see what's in downloads?
**A:** You see bandwidth but not file content. Encrypted transfers stay encrypted.

### Q: How long should I let it sniff?
**A:** 
- Quick check: 30 seconds
- Full analysis: 1-2 minutes
- Overnight audit: 8+ hours

### Q: Where are the logs saved?
**A:** In `traffic_logs/` folder as JSON files

### Q: Can I run this on a Raspberry Pi?
**A:** Technically yes, but performance will be slow with many devices

### Q: Does this affect network performance?
**A:** No, it's read-only. Zero network impact.

---

## ⚡ QUICK REFERENCE

### Start Sniffing (Programmatically)
```python
from network_sniffer import NetworkSniffer
import time

sniffer = NetworkSniffer("192.168.1.1")
sniffer.start_sniffing()
time.sleep(60)
sniffer.stop_sniffing()
```

### Get Summary
```python
summary = sniffer.get_summary()
print(f"Devices: {summary['unique_devices']}")
print(f"Suspicious: {summary['suspicious_devices_count']}")
```

### Check Specific Device
```python
device = sniffer.get_device_summary("192.168.1.100")
print(f"Sites visited: {device['http']['total_requests']}")
print(f"Data used: {device['traffic']['total_bytes']} bytes")
print(f"Risk: {device['security']['risk_level']}")
```

### Get Bandwidth Leaders
```python
bandwidth = sniffer.get_bandwidth_usage()
for device in bandwidth[:5]:
    print(f"{device['ip']}: {device['total_bytes']/1024/1024:.2f} MB")
```

### Find Threats
```python
threats = sniffer.get_suspicious_devices()
for device in threats:
    print(f"⚠️  {device['ip']}")
    for activity in device['activities']:
        print(f"  • {activity['reason']}")
```

### Export Data
```python
import json
data = sniffer.get_device_activity()
with open('network_report.json', 'w') as f:
    json.dump(data, f, indent=2)
```

---

## 🚨 TROUBLESHOOTING

| Problem | Solution |
|---------|----------|
| "Admin privileges required" | Run as Administrator (right-click) |
| "No devices detected" | Let it run 10+ seconds, check IP |
| "scapy not found" | Run: `pip install scapy` |
| "Wrong gateway IP" | Run `ipconfig`, find "Default Gateway" |
| "Getting zeros for traffic" | Devices need to generate traffic |
| "Permission denied" | Run Command Prompt as Administrator |
| "Module not found" | Ensure you're in hotspot_monitor directory |

---

## 📈 PERFORMANCE TIPS

1. **Let it Run**: First 10 seconds show fewer devices
2. **Generate Traffic**: Ask users to browse web
3. **Wired is Better**: Ethernet more reliable than WiFi
4. **One Device**: Run on dedicated monitoring PC
5. **Regular Logs**: Archive logs after few days
6. **Clean Install**: Fresh Python environment recommended

---

## 🛡️ SECURITY & LEGAL

### What You Can See:
- ✅ Websites visited
- ✅ Domains queried
- ✅ Bandwidth usage
- ✅ Ports and protocols
- ✅ Connection patterns

### What You CAN'T See:
- ❌ HTTPS page content (encrypted)
- ❌ VPN traffic details (encrypted)
- ❌ Email content (encrypted)
- ❌ Chat messages (encrypted)

### Legal Notice:
⚠️ Network monitoring may be regulated by law
- Use on networks you own/manage
- Get proper authorization
- Comply with local regulations
- Consider privacy laws (GDPR, CCPA, etc)
- Inform users if required by law
- Check with legal counsel

---

## 🎓 LEARNING PATH

### Beginner
1. Read: SETUP.md
2. Run: python sniffer_cli.py
3. Try: All menu options
4. Result: Understand what data is available

### Intermediate
1. Read: SNIFFER_README.md
2. Read: QUICKSTART.py
3. Write: Simple monitoring script
4. Result: Can automate monitoring tasks

### Advanced
1. Read: network_sniffer.py source code
2. Understand: Packet structure and parsing
3. Extend: Add custom threat detection
4. Result: Custom security analysis tool

---

## 📚 DOCUMENTATION MAP

```
├─ SETUP.md (START HERE)
│  └─ Installation & quick troubleshooting
│
├─ SNIFFER_README.md (REFERENCE)
│  ├─ Complete API documentation
│  ├─ Use cases & examples
│  ├─ JSON output format
│  ├─ Security features
│  └─ Legal considerations
│
├─ QUICKSTART.py (EXAMPLES)
│  ├─ Code snippets
│  ├─ Common tasks
│  ├─ Integration examples
│  └─ Best practices
│
├─ PROJECT_STRUCTURE.md (OVERVIEW)
│  ├─ Module breakdown
│  ├─ Data flow
│  ├─ Use cases
│  └─ Performance tips
│
└─ INDEX.md (THIS FILE)
   └─ Navigation & reference
```

---

## 🚀 GET STARTED NOW

### In 5 Minutes:
1. `pip install -r requirements.txt`
2. `python sniffer_cli.py`
3. Press 1 to start sniffing
4. Press 2 to see dashboard

### In 30 Minutes:
1. Follow SETUP.md
2. Run sniffer_cli.py
3. Try all menu options
4. Generate a report

### In 1 Hour:
1. Read SNIFFER_README.md
2. Review QUICKSTART.py
3. Write your own monitoring script
4. Integrate with your system

---

## 📞 HELP & SUPPORT

### Check These First:
1. SETUP.md - 90% of issues covered
2. SNIFFER_README.md - Full reference
3. Source code docstrings - Function details
4. QUICKSTART.py - Working examples

### If Still Stuck:
1. Verify running as Administrator
2. Check gateway IP with `ipconfig`
3. Ensure scapy installed: `pip list`
4. Review JSON logs for details
5. Try with wired connection

---

**Ready to start?** → Run `python sniffer_cli.py`

**Need more info?** → Read `SETUP.md`

**Want examples?** → Check `QUICKSTART.py`

**Full details?** → See `SNIFFER_README.md`
