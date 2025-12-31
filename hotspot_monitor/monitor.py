"""
Sniffer CLI - Command-line interface for network monitoring
"""
import sys
import time
from packet_analyzer import NetworkSniffer
from activity_display import SecurityDashboard


def print_banner():
    """Print application banner"""
    print("""
    
    ███╗   ██╗███████╗████████╗███████╗██╗  ██╗██╗   ██╗███╗   ██╗████████╗███████╗██████╗ 
    ████╗  ██║██╔════╝╚══██╔══╝██╔════╝██║  ██║██║   ██║████╗  ██║╚══██╔══╝██╔════╝██╔══██╗
    ██╔██╗ ██║█████╗     ██║   ███████╗███████║██║   ██║██╔██╗ ██║   ██║   █████╗  ██████╔╝
    ██║╚██╗██║██╔══╝     ██║   ╚════██║██╔══██║██║   ██║██║╚██╗██║   ██║   ██╔══╝  ██╔══██╗
    ██║ ╚████║███████╗   ██║   ███████║██║  ██║╚██████╔╝██║ ╚████║   ██║   ███████╗██║  ██║
    ╚═╝  ╚═══╝╚══════╝   ╚═╝   ╚══════╝╚═╝  ╚═╝ ╚═════╝ ╚═╝  ╚═══╝   ╚═╝   ╚══════╝╚═╝  ╚═╝
                                                                                          
    [*] PACKET ANALYSIS ENGINE v1.0
    [*] Advanced Network Reconnaissance Suite
    [*] ========================================
    
    [+] Capabilities:
        └─ Real-time packet sniffing & protocol analysis
        └─ DNS resolution logging
        └─ HTTP traffic inspection
        └─ Per-device bandwidth metrics
        └─ Anomaly & threat detection
        └─ Port scanning detection
        └─ Security event correlation
    
    [!] This tool is for authorized network analysis only
    """)


def print_menu():
    """Print main menu"""
    print("""
Main Menu:
  1. Start Network Sniffer
  2. View Dashboard
  3. List All Devices
  4. View Device Details
  5. Security Report
  6. Bandwidth Report
  7. Stop and Exit
    
Select option (1-7): """, end='')


def get_gateway_ip():
    """Get gateway IP from user"""
    print("""
Enter your network/router gateway IP:
  Default common gateways:
    • 192.168.1.1 (most common)
    • 192.168.0.1
    • 10.0.0.1
    • 192.168.137.1 (Windows Mobile Hotspot)
    
Gateway IP (leave blank for auto-detect): """, end='')
    
    gateway = input().strip()
    if not gateway:
        print("Using auto-detect...")
        return None
    return gateway


def main():
    """Main application loop"""
    print_banner()
    
    # Initialize sniffer
    gateway = get_gateway_ip()
    sniffer = NetworkSniffer(router_gateway=gateway)
    dashboard = SecurityDashboard(sniffer)
    
    if not sniffer.scapy_available:
        print("\n❌ ERROR: scapy is not installed!")
        print("Install it with: pip install scapy")
        print("\nWithout scapy, the sniffer cannot function.")
        sys.exit(1)
    
    print("\n✅ Scapy available - sniffer ready")
    
    running = True
    sniffer_active = False
    
    while running:
        if not sniffer_active:
            print_menu()
            
            try:
                choice = input().strip()
                
                if choice == '1':
                    # Start sniffer
                    print("\n🟢 Starting sniffer...")
                    if sniffer.start_sniffing():
                        sniffer_active = True
                        print("✅ Sniffer started. Give it 5-10 seconds to capture packets...")
                        print("Press enter to continue...")
                        input()
                    else:
                        print("❌ Failed to start sniffer")
                
                elif choice == '2':
                    if len(sniffer.devices) == 0:
                        print("\n⚠️  No devices detected yet. Start the sniffer first.")
                    else:
                        dashboard.print_simple_dashboard()
                        print("Press enter to continue...")
                        input()
                
                elif choice == '3':
                    if len(sniffer.devices) == 0:
                        print("\n⚠️  No devices detected yet. Start the sniffer first.")
                    else:
                        dashboard.print_all_devices()
                        print("Press enter to continue...")
                        input()
                
                elif choice == '4':
                    if len(sniffer.devices) == 0:
                        print("\n⚠️  No devices detected yet. Start the sniffer first.")
                    else:
                        print("\nAvailable devices:")
                        for i, ip in enumerate(sorted(sniffer.devices.keys()), 1):
                            print(f"  {i}. {ip}")
                        
                        print("\nEnter device IP: ", end='')
                        ip = input().strip()
                        
                        if ip in sniffer.devices:
                            dashboard.display_device_details(ip)
                            print("Press enter to continue...")
                            input()
                        else:
                            print(f"❌ Device {ip} not found")
                
                elif choice == '5':
                    if len(sniffer.devices) == 0:
                        print("\n⚠️  No devices detected yet. Start the sniffer first.")
                    else:
                        dashboard.print_security_report()
                        print("Press enter to continue...")
                        input()
                
                elif choice == '6':
                    if len(sniffer.devices) == 0:
                        print("\n⚠️  No devices detected yet. Start the sniffer first.")
                    else:
                        dashboard.print_bandwidth_report()
                        print("Press enter to continue...")
                        input()
                
                elif choice == '7':
                    print("\n👋 Exiting...")
                    running = False
                
                else:
                    print("❌ Invalid option")
            
            except KeyboardInterrupt:
                print("\n\n👋 Interrupted. Exiting...")
                running = False
            except Exception as e:
                print(f"❌ Error: {e}")
        
        else:
            # Sniffer is active
            print("\n🔴 SNIFFER ACTIVE - Capturing packets...")
            print("Options while sniffing:")
            print("  1. Show live dashboard")
            print("  2. Show all devices")
            print("  3. Stop sniffer")
            print("  4. View security report")
            print("\nSelect option (1-4): ", end='')
            
            try:
                choice = input().strip()
                
                if choice == '1':
                    dashboard.print_simple_dashboard()
                    print("Press enter to continue...")
                    input()
                
                elif choice == '2':
                    dashboard.print_all_devices()
                    print("Press enter to continue...")
                    input()
                
                elif choice == '3':
                    print("\n🛑 Stopping sniffer...")
                    sniffer.stop_sniffing()
                    sniffer_active = False
                    time.sleep(1)
                    print("✅ Sniffer stopped")
                
                elif choice == '4':
                    dashboard.print_security_report()
                    print("Press enter to continue...")
                    input()
                
                else:
                    print("❌ Invalid option")
            
            except KeyboardInterrupt:
                print("\n\n🛑 Stopping sniffer...")
                sniffer.stop_sniffing()
                sniffer_active = False
                time.sleep(1)
                print("✅ Sniffer stopped - returning to menu")
            except Exception as e:
                print(f"❌ Error: {e}")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 Exiting...")
        sys.exit(0)
