"""
Security Dashboard for Network Monitoring
Real-time display of network activity and threats
"""
import sys
from datetime import datetime
from typing import Dict, List
from collections import defaultdict

try:
    import curses
    CURSES_AVAILABLE = True
except ImportError:
    CURSES_AVAILABLE = False


class SecurityDashboard:
    """Real-time security dashboard for network monitoring"""
    
    def __init__(self, sniffer):
        """
        Initialize dashboard
        
        Args:
            sniffer: NetworkSniffer instance to pull data from
        """
        self.sniffer = sniffer
        self.curses_available = CURSES_AVAILABLE
    
    def format_bytes(self, bytes_val: int) -> str:
        """Format bytes to human-readable format"""
        for unit in ['B', 'KB', 'MB', 'GB']:
            if bytes_val < 1024:
                return f"{bytes_val:.2f} {unit}"
            bytes_val /= 1024
        return f"{bytes_val:.2f} TB"
    
    def print_simple_dashboard(self):
        """Print simple text dashboard (no curses)"""
        print("\033[2J\033[H")  # Clear screen
        
        summary = self.sniffer.get_summary()
        
        # Header
        print("=" * 100)
        print(f"  NETWORK SECURITY DASHBOARD - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print("=" * 100)
        
        # Overview
        print(f"\n📊 NETWORK OVERVIEW")
        print(f"  Total Packets Captured: {summary['total_packets_captured']:,}")
        print(f"  Total Data: {self.format_bytes(summary['total_bytes_captured'])}")
        print(f"  Connected Devices: {summary['unique_devices']}")
        print(f"  Suspicious Devices: {summary['suspicious_devices_count']}")
        print(f"  Status: {'🟢 SNIFFING ACTIVE' if self.sniffer.capturing else '🔴 INACTIVE'}")
        
        # Top Bandwidth Users
        if summary['bandwidth_top_users']:
            print(f"\n📈 TOP BANDWIDTH USERS")
            for i, user in enumerate(summary['bandwidth_top_users'], 1):
                print(f"  {i}. {user['ip']} ({user['mac']})")
                print(f"     ↓ {self.format_bytes(user['bytes_received'])} | "
                      f"↑ {self.format_bytes(user['bytes_sent'])} | "
                      f"Total: {self.format_bytes(user['total_bytes'])}")
        
        # Top DNS Queries
        if summary['top_dns_queries']:
            print(f"\n🔍 TOP DNS QUERIES")
            for i, query in enumerate(summary['top_dns_queries'][:10], 1):
                print(f"  {i}. {query['domain']} ({query['count']} queries)")
        
        # Top HTTP Hosts
        if summary['top_http_hosts']:
            print(f"\n🌐 TOP HTTP HOSTS")
            for i, host in enumerate(summary['top_http_hosts'][:10], 1):
                print(f"  {i}. {host['host']} ({host['count']} requests)")
        
        # Suspicious Activity
        if summary['most_suspicious']:
            print(f"\n⚠️  SUSPICIOUS DEVICES")
            for device in summary['most_suspicious']:
                print(f"  {device['ip']} ({device['mac']})")
                print(f"     Suspicious Activities: {device['suspicious_count']}")
                for activity in device['activities'][-3:]:
                    print(f"       • {activity['reason']} @ {activity['timestamp']}")
        
        print("\n" + "=" * 100)
    
    def display_device_details(self, ip: str):
        """Display detailed information for a device"""
        print("\033[2J\033[H")  # Clear screen
        
        device_info = self.sniffer.get_device_summary(ip)
        
        if not device_info:
            print(f"Device {ip} not found")
            return
        
        print("=" * 100)
        print(f"  DEVICE DETAILS - {ip}")
        print("=" * 100)
        
        # Basic Info
        print(f"\n📱 DEVICE INFORMATION")
        print(f"  IP Address: {device_info['ip']}")
        print(f"  MAC Address: {device_info['mac']}")
        print(f"  Status: {'🟢 Online' if device_info['status']['online'] else '🔴 Offline'}")
        print(f"  First Seen: {device_info['status']['first_seen']}")
        print(f"  Last Seen: {device_info['status']['last_seen']}")
        
        # Traffic
        print(f"\n📊 TRAFFIC STATISTICS")
        print(f"  Bytes Sent: {self.format_bytes(device_info['traffic']['bytes_sent'])}")
        print(f"  Bytes Received: {self.format_bytes(device_info['traffic']['bytes_received'])}")
        print(f"  Total Data: {self.format_bytes(device_info['traffic']['total_bytes'])}")
        print(f"  Packets Sent: {device_info['traffic']['packets_sent']:,}")
        print(f"  Packets Received: {device_info['traffic']['packets_received']:,}")
        
        # DNS
        print(f"\n🔍 DNS ACTIVITY ({device_info['dns']['total_queries']} queries)")
        for query in device_info['dns']['recent_queries'][-5:]:
            print(f"  • {query['domain']} @ {query['timestamp']}")
        
        # HTTP
        print(f"\n🌐 HTTP ACTIVITY ({device_info['http']['total_requests']} requests)")
        for request in device_info['http']['recent_requests'][-5:]:
            print(f"  • {request['method']} {request['host']}{request['path']} @ {request['timestamp']}")
        
        # Connections
        print(f"\n🔗 CONNECTION INFORMATION")
        print(f"  Unique Remote IPs: {device_info['connections']['unique_ips']}")
        print(f"  Ports Used: {device_info['connections']['ports_used']}")
        print(f"  Most Common Ports:")
        for port, count in device_info['connections']['most_common_ports']:
            print(f"    Port {port}: {count} connections")
        
        # Security
        security = device_info['security']
        risk_color = '🔴' if security['risk_level'] == 'high' else '🟡' if security['risk_level'] == 'medium' else '🟢'
        print(f"\n🔒 SECURITY ASSESSMENT")
        print(f"  Risk Level: {risk_color} {security['risk_level'].upper()}")
        print(f"  Suspicious Activities: {len(security['suspicious_activities'])}")
        for activity in security['suspicious_activities'][-5:]:
            print(f"    ⚠️  {activity['reason']} @ {activity['timestamp']}")
        print(f"  Port Scans Detected: {security['port_scans_detected']}")
        
        print("\n" + "=" * 100)
    
    def print_all_devices(self):
        """Print list of all devices on network"""
        print("\033[2J\033[H")  # Clear screen
        
        print("=" * 120)
        print(f"  ALL DEVICES ON NETWORK - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print("=" * 120)
        
        devices = sorted(
            self.sniffer.devices.items(),
            key=lambda x: x[1].bytes_sent + x[1].bytes_received,
            reverse=True
        )
        
        print(f"\n{'IP Address':<15} {'MAC Address':<20} {'Status':<12} {'Data Usage':<20} "
              f"{'DNS Queries':<15} {'HTTP Reqs':<12} {'Risk':<12}")
        print("-" * 120)
        
        for ip, device in devices:
            online = '🟢 Online' if (datetime.now() - device.last_seen).total_seconds() < 60 else '🔴 Offline'
            total_data = device.bytes_sent + device.bytes_received
            
            risk_level = 'High' if len(device.suspicious_activities) > 5 else \
                        'Medium' if len(device.suspicious_activities) > 0 else 'Low'
            
            risk_color = '🔴' if risk_level == 'High' else '🟡' if risk_level == 'Medium' else '🟢'
            
            print(f"{ip:<15} {device.mac or 'Unknown':<20} {online:<12} {self.format_bytes(total_data):<20} "
                  f"{device.dns_count:<15} {device.http_count:<12} {risk_color} {risk_level:<10}")
        
        print("\n" + "=" * 120)
    
    def print_security_report(self):
        """Print comprehensive security report"""
        print("\033[2J\033[H")  # Clear screen
        
        print("=" * 100)
        print(f"  SECURITY INCIDENT REPORT - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print("=" * 100)
        
        suspicious = self.sniffer.get_suspicious_devices()
        
        if not suspicious:
            print("\n✅ NO SUSPICIOUS ACTIVITY DETECTED")
        else:
            print(f"\n⚠️  FOUND {len(suspicious)} DEVICES WITH SUSPICIOUS ACTIVITY\n")
            
            for device in suspicious:
                print(f"  🚨 {device['ip']} ({device['mac']})")
                print(f"     Threat Count: {device['suspicious_count']}")
                print(f"     Port Scans: {device['port_scans_detected']}")
                print(f"     Activities:")
                for activity in device['activities']:
                    print(f"       • {activity['reason']}")
                print()
        
        print("=" * 100)
    
    def print_bandwidth_report(self):
        """Print bandwidth usage report"""
        print("\033[2J\033[H")  # Clear screen
        
        print("=" * 100)
        print(f"  BANDWIDTH USAGE REPORT - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print("=" * 100)
        
        bandwidth = self.sniffer.get_bandwidth_usage()
        
        if not bandwidth:
            print("\nNo bandwidth data available")
        else:
            total_bytes = sum(d['total_bytes'] for d in bandwidth)
            
            print(f"\nTotal Network Traffic: {self.format_bytes(total_bytes)}\n")
            print(f"{'IP Address':<15} {'MAC':<20} {'Download':<15} {'Upload':<15} "
                  f"{'Total':<15} {'% of Total':<12}")
            print("-" * 95)
            
            for device in bandwidth:
                pct = (device['total_bytes'] / total_bytes * 100) if total_bytes > 0 else 0
                print(f"{device['ip']:<15} {device['mac'] or 'Unknown':<20} "
                      f"{self.format_bytes(device['bytes_received']):<15} "
                      f"{self.format_bytes(device['bytes_sent']):<15} "
                      f"{self.format_bytes(device['total_bytes']):<15} {pct:>6.1f}%")
        
        print("\n" + "=" * 100)
