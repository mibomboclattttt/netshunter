"""
Advanced Network Sniffer for Router/Hotspot Monitoring
Captures and analyzes all network traffic on the network
Logs DNS queries, HTTP requests, and suspicious activities
"""
import subprocess
import re
from datetime import datetime
from typing import Dict, List, Optional, Set
from collections import defaultdict
import socket
import struct

try:
    from scapy.all import (
        sniff, IP, TCP, UDP, ICMP, DNS, DNSQR, ARP, 
        Raw, IPv6, DHCP, HTTP
    )
    SCAPY_AVAILABLE = True
except ImportError:
    SCAPY_AVAILABLE = False


class NetworkActivity:
    """Tracks network activity for a device"""
    
    def __init__(self, ip: str, mac: str = None):
        self.ip = ip
        self.mac = mac
        self.first_seen = datetime.now()
        self.last_seen = datetime.now()
        
        # Traffic tracking
        self.bytes_sent = 0
        self.bytes_received = 0
        self.packets_sent = 0
        self.packets_received = 0
        
        # DNS queries
        self.dns_queries = []  # List of domain queries
        self.dns_count = 0
        
        # HTTP activity
        self.http_requests = []  # List of HTTP requests (URL, method, host)
        self.http_count = 0
        
        # Connection tracking
        self.open_connections = defaultdict(int)  # Remote IP -> count
        self.ports_used = defaultdict(int)  # Port -> count
        
        # Suspicious activity flags
        self.suspicious_activities = []  # List of suspicious behaviors
        self.port_scans_detected = 0
        self.protocol_anomalies = 0
    
    def record_dns_query(self, domain: str):
        """Log a DNS query"""
        self.dns_queries.append({
            'timestamp': datetime.now().isoformat(),
            'domain': domain
        })
        self.dns_count += 1
    
    def record_http_request(self, method: str, host: str, path: str = "/"):
        """Log an HTTP request"""
        self.http_requests.append({
            'timestamp': datetime.now().isoformat(),
            'method': method,
            'host': host,
            'path': path
        })
        self.http_count += 1
    
    def record_connection(self, remote_ip: str, remote_port: int):
        """Log an outgoing connection"""
        self.open_connections[remote_ip] += 1
        self.ports_used[remote_port] += 1
    
    def flag_suspicious(self, reason: str):
        """Flag suspicious activity"""
        self.suspicious_activities.append({
            'timestamp': datetime.now().isoformat(),
            'reason': reason
        })
    
    def to_dict(self) -> Dict:
        """Convert to dictionary for JSON logging"""
        return {
            'ip': self.ip,
            'mac': self.mac,
            'first_seen': self.first_seen.isoformat(),
            'last_seen': self.last_seen.isoformat(),
            'bytes_sent': self.bytes_sent,
            'bytes_received': self.bytes_received,
            'packets_sent': self.packets_sent,
            'packets_received': self.packets_received,
            'dns_queries': self.dns_queries[-100:],  # Last 100
            'dns_count': self.dns_count,
            'http_requests': self.http_requests[-50:],  # Last 50
            'http_count': self.http_count,
            'unique_connections': len(self.open_connections),
            'ports_used': dict(self.ports_used),
            'suspicious_activities': self.suspicious_activities[-20:]  # Last 20
        }


class NetworkSniffer:
    """Advanced network sniffer for monitoring router/hotspot traffic"""
    
    def __init__(self, router_gateway: str = None, network_interface: str = None):
        """
        Initialize network sniffer
        
        Args:
            router_gateway: Gateway IP to monitor (auto-detect if None)
            network_interface: Network interface to sniff on (auto-detect if None)
        """
        self.router_gateway = router_gateway or "192.168.1.1"
        self.network_interface = network_interface
        self.devices = {}  # IP -> NetworkActivity
        self.capturing = False
        
        # Traffic statistics
        self.total_packets = 0
        self.total_bytes = 0
        self.packet_loss = 0
        
        # Threat detection
        self.port_scan_threshold = 50  # Ports in short time = scan
        self.suspicious_ports = {
            4444, 5555, 6666, 8888,  # Common backdoor ports
            31337, 27374, 27665, 27666,  # Trojan ports
            12345, 12346, 27374  # More trojan ports
        }
        self.blocked_countries = set()  # Can be populated
        
        self.scapy_available = SCAPY_AVAILABLE
    
    def _get_or_create_device(self, ip: str, mac: str = None) -> NetworkActivity:
        """Get or create device activity tracker"""
        if ip not in self.devices:
            self.devices[ip] = NetworkActivity(ip, mac)
        elif mac:
            self.devices[ip].mac = mac
        return self.devices[ip]
    
    def _is_local_ip(self, ip: str) -> bool:
        """Check if IP is on local network"""
        # Support common local IP ranges
        local_ranges = [
            "192.168.",
            "10.",
            "172.16.", "172.17.", "172.18.", "172.19.",
            "172.20.", "172.21.", "172.22.", "172.23.",
            "172.24.", "172.25.", "172.26.", "172.27.",
            "172.28.", "172.29.", "172.30.", "172.31."
        ]
        return any(ip.startswith(r) for r in local_ranges)
    
    def _extract_http_request(self, packet_data: bytes) -> Optional[Dict]:
        """Extract HTTP request info from raw packet data"""
        try:
            # Look for HTTP methods
            if b'GET ' in packet_data or b'POST ' in packet_data or b'HEAD ' in packet_data:
                lines = packet_data.split(b'\r\n')
                if lines:
                    request_line = lines[0].decode('utf-8', errors='ignore').split()
                    if len(request_line) >= 2:
                        method = request_line[0]
                        path = request_line[1]
                        
                        # Extract Host header
                        host = None
                        for line in lines[1:]:
                            if b'Host:' in line:
                                host = line.decode('utf-8', errors='ignore').split('Host: ')[1].strip()
                                break
                        
                        return {
                            'method': method,
                            'path': path,
                            'host': host or 'unknown'
                        }
        except:
            pass
        return None
    
    def packet_sniffer_callback(self, packet):
        """Main packet sniffer callback - processes each packet"""
        try:
            # Skip non-IP packets
            if IP not in packet:
                return
            
            ip_layer = packet[IP]
            src_ip = ip_layer.src
            dst_ip = ip_layer.dst
            packet_size = len(packet)
            
            # Track local network traffic
            if not (self._is_local_ip(src_ip) or self._is_local_ip(dst_ip)):
                return
            
            self.total_packets += 1
            self.total_bytes += packet_size
            
            # Get source device
            src_device = self._get_or_create_device(src_ip)
            src_device.packets_sent += 1
            src_device.bytes_sent += packet_size
            src_device.last_seen = datetime.now()
            
            # Get destination device
            dst_device = self._get_or_create_device(dst_ip)
            dst_device.packets_received += 1
            dst_device.bytes_received += packet_size
            dst_device.last_seen = datetime.now()
            
            # Extract MAC addresses from ARP if available
            if ARP in packet:
                src_device.mac = packet[ARP].hwsrc
                dst_device.mac = packet[ARP].hwdst
            
            # TCP layer analysis
            if TCP in packet:
                tcp_layer = packet[TCP]
                dst_port = tcp_layer.dport
                
                src_device.record_connection(dst_ip, dst_port)
                
                # Check for suspicious ports
                if dst_port in self.suspicious_ports:
                    src_device.flag_suspicious(f"Connection to suspicious port {dst_port}")
                
                # HTTP detection (port 80)
                if dst_port == 80 and Raw in packet:
                    http_info = self._extract_http_request(bytes(packet[Raw].load))
                    if http_info:
                        src_device.record_http_request(
                            http_info['method'],
                            http_info['host'],
                            http_info['path']
                        )
            
            # UDP layer analysis
            if UDP in packet:
                udp_layer = packet[UDP]
                dst_port = udp_layer.dport
                
                src_device.record_connection(dst_ip, dst_port)
                
                # DNS detection (port 53)
                if dst_port == 53 and DNS in packet:
                    dns_layer = packet[DNS]
                    if dns_layer.qdcount > 0:
                        for question in dns_layer.qd:
                            domain = question.qname.decode('utf-8', errors='ignore').rstrip('.')
                            src_device.record_dns_query(domain)
                
                # Check for DNS over unusual ports (suspicious)
                if dst_port != 53 and DNS in packet:
                    src_device.flag_suspicious(f"DNS over non-standard port {dst_port}")
            
            # Detect port scanning behavior
            if len(src_device.ports_used) > self.port_scan_threshold:
                src_device.flag_suspicious("Potential port scanning detected")
                src_device.port_scans_detected += 1
        
        except Exception as e:
            pass  # Silently ignore packet processing errors
    
    def start_sniffing(self, interface: str = None, packet_count: int = 0):
        """
        Start sniffing network traffic
        
        Args:
            interface: Network interface to sniff on (auto-detect if None)
            packet_count: Max packets (0 = unlimited)
        
        Returns:
            bool: True if successful
        """
        if not self.scapy_available:
            print("Error: scapy not installed. Install with: pip install scapy")
            return False
        
        if self.capturing:
            print("Sniffing already active")
            return False
        
        self.capturing = True
        
        import threading
        
        def sniff_worker():
            try:
                print("Starting network sniffer...")
                sniff(
                    prn=self.packet_sniffer_callback,
                    iface=interface or self.network_interface,
                    store=False,
                    stop_filter=lambda x: not self.capturing
                )
            except PermissionError:
                print("Error: Requires administrator/root privileges!")
                self.capturing = False
            except Exception as e:
                print(f"Sniffer error: {e}")
                self.capturing = False
        
        thread = threading.Thread(target=sniff_worker, daemon=True)
        thread.start()
        return True
    
    def stop_sniffing(self):
        """Stop sniffing"""
        self.capturing = False
    
    def get_device_activity(self, ip: str = None) -> Dict:
        """Get activity for specific device or all devices"""
        if ip:
            if ip in self.devices:
                return self.devices[ip].to_dict()
            return None
        
        return {ip: device.to_dict() for ip, device in self.devices.items()}
    
    def get_suspicious_devices(self) -> List[Dict]:
        """Get devices with suspicious activity"""
        suspicious = []
        for ip, device in self.devices.items():
            if device.suspicious_activities:
                suspicious.append({
                    'ip': ip,
                    'mac': device.mac,
                    'suspicious_count': len(device.suspicious_activities),
                    'activities': device.suspicious_activities[-5:],  # Last 5
                    'port_scans_detected': device.port_scans_detected
                })
        return sorted(suspicious, key=lambda x: x['suspicious_count'], reverse=True)
    
    def get_top_dns_queries(self, top_n: int = 20) -> List[Dict]:
        """Get most common DNS queries across all devices"""
        dns_stats = defaultdict(int)
        
        for device in self.devices.values():
            for query in device.dns_queries:
                dns_stats[query['domain']] += 1
        
        return sorted(
            [{'domain': k, 'count': v} for k, v in dns_stats.items()],
            key=lambda x: x['count'],
            reverse=True
        )[:top_n]
    
    def get_top_http_hosts(self, top_n: int = 20) -> List[Dict]:
        """Get most visited HTTP hosts"""
        http_stats = defaultdict(int)
        
        for device in self.devices.values():
            for request in device.http_requests:
                http_stats[request['host']] += 1
        
        return sorted(
            [{'host': k, 'count': v} for k, v in http_stats.items()],
            key=lambda x: x['count'],
            reverse=True
        )[:top_n]
    
    def get_bandwidth_usage(self) -> List[Dict]:
        """Get bandwidth usage per device"""
        usage = []
        for ip, device in self.devices.items():
            total_bytes = device.bytes_sent + device.bytes_received
            if total_bytes > 0:
                usage.append({
                    'ip': ip,
                    'mac': device.mac,
                    'bytes_sent': device.bytes_sent,
                    'bytes_received': device.bytes_received,
                    'total_bytes': total_bytes,
                    'packets_sent': device.packets_sent,
                    'packets_received': device.packets_received
                })
        
        return sorted(usage, key=lambda x: x['total_bytes'], reverse=True)
    
    def get_summary(self) -> Dict:
        """Get overall sniffer summary"""
        suspicious_devices = self.get_suspicious_devices()
        
        return {
            'total_packets_captured': self.total_packets,
            'total_bytes_captured': self.total_bytes,
            'unique_devices': len(self.devices),
            'is_sniffing': self.capturing,
            'suspicious_devices_count': len(suspicious_devices),
            'top_dns_queries': self.get_top_dns_queries(10),
            'top_http_hosts': self.get_top_http_hosts(10),
            'bandwidth_top_users': self.get_bandwidth_usage()[:5],
            'most_suspicious': suspicious_devices[:5]
        }
    
    def get_device_summary(self, ip: str) -> Dict:
        """Get detailed summary for a specific device"""
        if ip not in self.devices:
            return None
        
        device = self.devices[ip]
        
        return {
            'ip': ip,
            'mac': device.mac,
            'status': {
                'first_seen': device.first_seen.isoformat(),
                'last_seen': device.last_seen.isoformat(),
                'online': (datetime.now() - device.last_seen).total_seconds() < 60
            },
            'traffic': {
                'bytes_sent': device.bytes_sent,
                'bytes_received': device.bytes_received,
                'total_bytes': device.bytes_sent + device.bytes_received,
                'packets_sent': device.packets_sent,
                'packets_received': device.packets_received,
                'total_packets': device.packets_sent + device.packets_received
            },
            'dns': {
                'total_queries': device.dns_count,
                'recent_queries': device.dns_queries[-10:]
            },
            'http': {
                'total_requests': device.http_count,
                'recent_requests': device.http_requests[-10:]
            },
            'connections': {
                'unique_ips': len(device.open_connections),
                'ports_used': len(device.ports_used),
                'most_common_ports': sorted(
                    device.ports_used.items(),
                    key=lambda x: x[1],
                    reverse=True
                )[:5]
            },
            'security': {
                'suspicious_activities': device.suspicious_activities,
                'port_scans_detected': device.port_scans_detected,
                'risk_level': 'high' if len(device.suspicious_activities) > 5 else 
                             'medium' if len(device.suspicious_activities) > 0 else 'low'
            }
        }
