# 🎯 Network Security Sniffer - Complete Solution

## What You Now Have

A **complete network monitoring system** for your computer shop that can:

### 👀 SEE WHAT PEOPLE ARE DOING
- Which websites they visit
- Which domains they look up
- How much bandwidth they use
- What ports/protocols they use
- When they're online
- Connection patterns

### 🚨 DETECT THREATS
- Malware trying to communicate
- Port scanning attacks
- Suspicious connections
- DNS tunneling
- Unusual activity patterns
- Risk assessment per device

### 📊 GENERATE REPORTS
- Real-time live dashboard
- Device list with status
- Detailed activity for each device
- Security threat reports
- Bandwidth usage breakdown
- JSON export for audits

---

## 🚀 HOW TO USE (5 MINUTES)

### Step 1: Setup
```bash
pip install -r requirements.txt
```

### Step 2: Run (as Administrator!)
```bash
python sniffer_cli.py
```

### Step 3: Follow Menu
```
1. Start sniffer
2. View dashboard
3. Select device to inspect
4. View security report
```

---

## 📁 WHAT'S INCLUDED

```
hotspot_monitor/
├─ sniffer_cli.py ..................... ⭐ THE MAIN TOOL
├─ network_sniffer.py ................ Core packet capture
├─ security_dashboard.py ............ Reporting & display
│
├─ DOCUMENTATION:
├─ SETUP.md .......................... Installation (start here!)
├─ SNIFFER_README.md ................. Full documentation
├─ QUICKSTART.py ..................... Code examples
├─ PROJECT_STRUCTURE.md ............ How it works
└─ INDEX.md .......................... This guide

Plus: Legacy hotspot modules (optional)
```

---

## 💡 FOR YOUR COMP SHOP

### Use Case 1: Bandwidth Hogs
```
Problem: Network is slow
Solution: 
  1. Run sniffer
  2. Check bandwidth report
  3. See who's using most
  4. Take action
```

### Use Case 2: Suspicious User
```
Problem: User activity seems off
Solution:
  1. Get their IP
  2. View their device details
  3. See all their activity:
     - Sites visited
     - Bandwidth
     - Connections
  4. Decide what to do
```

### Use Case 3: Detect Malware
```
Problem: Might have malware on network
Solution:
  1. Run sniffer 1-2 minutes
  2. Check security report
  3. Look for:
     - Suspicious ports
     - Unusual connections
     - Port scanning
  4. Isolate if found
```

### Use Case 4: Audit Trail
```
Problem: Need to log activity
Solution:
  1. Run sniffer during business hours
  2. Export JSON logs
  3. Keep for compliance
  4. Review when needed
```

---

## 🔍 WHAT GETS CAPTURED PER DEVICE

### Basic Info:
- ✅ IP address
- ✅ MAC address
- ✅ Online/offline status
- ✅ First seen / Last seen

### Traffic:
- ✅ Bytes sent/received
- ✅ Packets sent/received
- ✅ Total bandwidth used
- ✅ Traffic patterns

### DNS (Domains):
- ✅ Every domain looked up
- ✅ Timestamp of lookup
- ✅ Count of queries
- ✅ Top domains

### HTTP (Websites):
- ✅ Every site visited
- ✅ HTTP method (GET/POST)
- ✅ Full URL path
- ✅ Timestamp of request

### Connections:
- ✅ Remote IPs connected to
- ✅ Remote ports used
- ✅ Unique destinations
- ✅ Port usage frequency

### Security:
- ✅ Suspicious activities flagged
- ✅ Port scans detected
- ✅ Backdoor connections
- ✅ Risk level assessment

---

## 🎛️ MENU OPTIONS EXPLAINED

### Option 1: Start Sniffer
Begins capturing all network traffic
⏱️ Wait 10+ seconds before viewing results
💡 Let it run for 1-2 minutes for good data

### Option 2: View Dashboard
Live overview of network:
- Total packets captured
- Connected devices
- Suspicious activities
- Top bandwidth users
- Top websites visited

### Option 3: List All Devices
Shows every device on network:
- IP address
- MAC address
- Online/offline
- Bandwidth used
- Risk level

### Option 4: Device Details
Deep dive into one device:
- Complete traffic history
- All sites visited
- All DNS queries
- All connections
- Security assessment

### Option 5: Security Report
Threat analysis:
- Devices with suspicious activity
- Type of threats detected
- Port scans found
- Suspicious connections

### Option 6: Bandwidth Report
Traffic breakdown:
- Who uses most bandwidth
- Download vs upload
- Percentage of total
- Detailed per device

---

## ⚡ QUICK COMMANDS

### If Using Python Directly:
```python
from network_sniffer import NetworkSniffer
import time

# Start monitoring
sniffer = NetworkSniffer("192.168.1.1")
sniffer.start_sniffing()

# Let it run
time.sleep(60)

# See results
summary = sniffer.get_summary()
print(f"Devices found: {summary['unique_devices']}")
print(f"Suspicious: {summary['suspicious_devices_count']}")

# Stop
sniffer.stop_sniffing()
```

---

## 🔧 FINDING YOUR ROUTER IP

Most Common:
- **192.168.1.1** ← Try this first!
- 192.168.0.1
- 10.0.0.1
- 192.168.137.1 (Windows Hotspot)

### How to Find Yours:
**Windows:**
1. Open Command Prompt
2. Type: `ipconfig`
3. Look for "Default Gateway"
4. That's your router IP

**Linux/Mac:**
1. Open Terminal
2. Type: `netstat -nr | grep default`
3. First number is your router IP

---

## 🚨 IMPORTANT NOTES

### MUST RUN AS ADMINISTRATOR
- Windows: Right-click Command Prompt → Run as Administrator
- Linux: `sudo python3 sniffer_cli.py`
- Mac: `sudo python3 sniffer_cli.py`

### MUST BE ON SAME NETWORK
Your monitoring PC must be connected to the same network as the devices you want to monitor

### SCAPY MUST BE INSTALLED
```bash
pip install scapy
```

### GIVE IT TIME
First 10 seconds = few devices
After 1 minute = most devices
After 5+ minutes = complete picture

---

## 🎯 REALISTIC TIMELINE

### First 30 Seconds
- Some devices appear
- Traffic starts flowing
- Initial statistics

### After 1 Minute
- Most devices visible
- Traffic patterns clear
- Basic analysis available

### After 5 Minutes
- Complete device list
- Traffic patterns obvious
- Good data for decisions

### After 1 Hour
- Comprehensive history
- All user activities
- Full threat assessment

---

## ✅ CHECKLIST BEFORE RUNNING

- [ ] Administrator privileges enabled
- [ ] Correct gateway IP identified
- [ ] Scapy installed (`pip list | grep scapy`)
- [ ] On same network as devices to monitor
- [ ] Enough disk space for logs
- [ ] Network is active (devices connected)

---

## 📊 SAMPLE OUTPUT

### Dashboard:
```
Connected devices: 5
Total packets: 12,543
Total bandwidth: 245 MB

Top Bandwidth Users:
  1. 192.168.1.100: 145 MB
  2. 192.168.1.101: 78 MB
  3. 192.168.1.102: 22 MB

Suspicious Devices: 1
  ⚠️  192.168.1.105: Connection to port 4444
```

### Device Details:
```
Device: 192.168.1.100
Status: 🟢 Online
Bandwidth: 145 MB
DNS Queries: 342
Websites: 78
Risk Level: 🟢 Low

Top Sites:
  1. youtube.com (45 requests)
  2. google.com (38 requests)
  3. facebook.com (28 requests)
```

---

## 🎓 LEARNING RESOURCES

### READ THESE:
1. **SETUP.md** (5 min) - How to install
2. **SNIFFER_README.md** (15 min) - Full docs
3. **QUICKSTART.py** (10 min) - Code examples

### THEN TRY:
1. Run `python sniffer_cli.py`
2. Try each menu option
3. Generate a report
4. Write your own script

---

## 🆘 MOST COMMON ISSUES

| Issue | Fix |
|-------|-----|
| "No admin" | Right-click → Run as Admin |
| "No devices" | Wait 10+ seconds, check IP |
| "scapy not found" | `pip install scapy` |
| "Wrong IP?" | Run `ipconfig`, find Default Gateway |
| "Getting zeros?" | Wait longer, generate traffic |

---

## 🚀 YOU'RE READY!

### Next Steps:
1. ✅ Install: `pip install -r requirements.txt`
2. ✅ Run: `python sniffer_cli.py` (as Admin)
3. ✅ Choose option 1 to start
4. ✅ View results in dashboard

### Questions?
- Read SETUP.md
- Check SNIFFER_README.md
- Run QUICKSTART.py examples

---

## 💡 BONUS TIPS FOR COMP SHOP

### Best Practices:
1. **Run Daily**: Log activity for compliance
2. **Check Regularly**: Monitor suspicious devices
3. **Export Logs**: Keep for records
4. **Educate Users**: Tell them it's monitored
5. **Set Policy**: What's allowed/not allowed

### Advanced:
1. Archive old logs
2. Compare baselines
3. Set alerts for high usage
4. Track bandwidth trends
5. Integrate with firewall

### Integration:
JSON logs can be imported to:
- Excel (for reports)
- Python (for analysis)
- SQL database (for archival)
- SIEM systems (for enterprise)

---

**🎉 YOU'VE GOT A PROFESSIONAL NETWORK MONITORING TOOL!**

Start with: `python sniffer_cli.py`

Good luck! 🚀
