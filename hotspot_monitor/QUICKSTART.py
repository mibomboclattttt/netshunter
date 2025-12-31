"""
Quick Start Guide for Network Sniffer
Get up and running in 5 minutes
"""

# INSTALLATION (1 minute)
# =====================
# 1. Open Command Prompt as Administrator
# 2. Navigate to the hotspot_monitor folder
# 3. Run: pip install -r requirements.txt
# 4. Done!

# RUNNING THE SNIFFER (2 minutes)
# ==============================
# 1. Open Command Prompt as Administrator
# 2. Navigate to hotspot_monitor folder
# 3. Run: python monitor.py
# 4. Follow the menu prompts

# QUICK PYTHON SCRIPT EXAMPLES
# ============================

# Example 1: Monitor your network for 1 minute
# ============================================
from packet_analyzer import NetworkSniffer
import time

sniffer = NetworkSniffer(router_gateway="192.168.1.1")  # Change IP if needed
sniffer.start_sniffing()

print("Sniffing for 60 seconds...")
time.sleep(60)

sniffer.stop_sniffing()

# Print results
summary = sniffer.get_summary()
print(f"\n✅ Capture Complete!")
print(f"Found {summary['unique_devices']} devices")
print(f"Captured {summary['total_packets_captured']:,} packets")
print(f"Data: {summary['total_bytes_captured'] / 1024 / 1024:.2f} MB")
print(f"Suspicious devices: {summary['suspicious_devices_count']}")


# Example 2: Get detailed activity for one device
# ===============================================
# After sniffing, get info on a specific device:

device_ip = "192.168.1.100"
details = sniffer.get_device_summary(device_ip)

if details:
    print(f"\nDevice: {device_ip}")
    print(f"Traffic: {details['traffic']['total_bytes'] / 1024} KB")
    print(f"DNS Queries: {details['dns']['total_queries']}")
    print(f"Websites Visited: {details['http']['total_requests']}")
    print(f"Risk Level: {details['security']['risk_level']}")


# Example 3: Find suspicious devices
# ==================================

suspicious = sniffer.get_suspicious_devices()
if suspicious:
    print("\n🚨 Suspicious Devices Found:")
    for device in suspicious:
        print(f"  {device['ip']}: {device['suspicious_count']} activities")
else:
    print("\n✅ No suspicious activity detected")


# Example 4: Get bandwidth usage
# ==============================

bandwidth = sniffer.get_bandwidth_usage()
print("\nTop Bandwidth Users:")
for i, device in enumerate(bandwidth[:5], 1):
    mb = device['total_bytes'] / 1024 / 1024
    print(f"  {i}. {device['ip']}: {mb:.2f} MB")


# Example 5: See what websites people are visiting
# ================================================

hosts = sniffer.get_top_http_hosts(top_n=10)
print("\nMost Visited Websites:")
for host in hosts:
    print(f"  {host['host']}: {host['count']} requests")


# Example 6: See what domains are being queried
# ============================================

domains = sniffer.get_top_dns_queries(top_n=10)
print("\nMost Queried Domains:")
for domain in domains:
    print(f"  {domain['domain']}: {domain['count']} queries")


# FINDING YOUR ROUTER IP
# =====================
# Windows:
#   1. Open Command Prompt
#   2. Type: ipconfig
#   3. Look for "Default Gateway" - that's your router IP
#
# Mac/Linux:
#   1. Open Terminal
#   2. Type: netstat -nr | grep default
#   3. Or: route -n | grep default


# WHAT YOU'LL SEE
# ==============
# 
# Dashboard shows:
#   • Total packets captured
#   • Connected devices
#   • Bandwidth usage per device
#   • DNS queries
#   • HTTP requests
#   • Suspicious activity alerts
#
# For each device you can see:
#   • Online/offline status
#   • Traffic volume (up/down)
#   • Websites visited
#   • All DNS lookups
#   • Suspicious behaviors
#   • Risk assessment (Low/Medium/High)


# IMPORTANT NOTES FOR COMP SHOP
# =============================
#
# 1. ALWAYS run as Administrator
# 2. Run on a machine on the same network
# 3. Let it sniff for 1-2 minutes to see activity
# 4. Can detect:
#    ✅ Websites visited
#    ✅ Downloads
#    ✅ Streaming (Netflix, YouTube, etc)
#    ✅ Gaming traffic
#    ✅ Malware connections
#    ✅ Port scanning
#    ✅ Bandwidth hogging
#
# 5. Cannot detect (encrypted):
#    ❌ HTTPS content details
#    ❌ VPN traffic content
#    ❌ Specific files in transfers
#
# 6. Best practices:
#    • Run during peak hours
#    • Keep logs for audit trail
#    • Check suspicious devices immediately
#    • Monitor for malware connections


# TROUBLESHOOTING
# ===============
#
# Problem: "No devices detected"
# Solution: Let sniffer run for 10+ seconds, devices might be quiet
#
# Problem: "Permission denied" or "Access denied"
# Solution: Run as Administrator
#           Right-click → "Run as Administrator"
#
# Problem: "scapy not found"
# Solution: pip install scapy
#
# Problem: Getting wrong IP?
# Solution: Use ipconfig to find your real router IP
#          192.168.1.1 is the most common


# ADVANCED: Running 24/7 Monitor
# ==============================
import threading

def monitor_network():
    sniffer = NetworkSniffer(router_gateway="192.168.1.1")
    sniffer.start_sniffing()
    
    try:
        while True:
            time.sleep(300)  # Every 5 minutes
            
            summary = sniffer.get_summary()
            if summary['suspicious_devices_count'] > 0:
                print(f"⚠️  ALERT: {summary['suspicious_devices_count']} suspicious devices!")
                for device in sniffer.get_suspicious_devices():
                    print(f"  {device['ip']}: {device['activities']}")
    
    except KeyboardInterrupt:
        sniffer.stop_sniffing()

# Run in background thread
monitor_thread = threading.Thread(target=monitor_network, daemon=True)
monitor_thread.start()
