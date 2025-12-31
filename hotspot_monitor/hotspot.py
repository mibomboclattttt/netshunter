"""
Hotspot management module for Windows
Handles creation and teardown of wireless hotspot
"""
import subprocess
import json
import re
from typing import Optional, Dict, List


class HotspotManager:
    """Manages wireless hotspot creation and configuration on Windows"""
    
    def __init__(self, ssid: str = "PythonHotspot", password: str = "SecurePass123"):
        self.ssid = ssid
        self.password = password
        self.is_active = False
    
    def start(self) -> bool:
        """Start the mobile hotspot"""
        try:
            cmd = f'netsh wlan set hostednetwork mode=allow ssid={self.ssid} key={self.password}'
            result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
            
            if result.returncode != 0:
                print(f"Error setting up hotspot: {result.stderr}")
                return False
            
            cmd = 'netsh wlan start hostednetwork'
            result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
            
            if result.returncode != 0:
                print(f"Error starting hotspot: {result.stderr}")
                return False
            
            self.is_active = True
            print(f"Hotspot '{self.ssid}' started successfully!")
            return True
            
        except Exception as e:
            print(f"Exception starting hotspot: {e}")
            return False
    
    def stop(self) -> bool:
        """Stop the mobile hotspot"""
        try:
            cmd = 'netsh wlan stop hostednetwork'
            result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
            
            if result.returncode != 0:
                print(f"Error stopping hotspot: {result.stderr}")
                return False
            
            self.is_active = False
            print("Hotspot stopped successfully!")
            return True
            
        except Exception as e:
            print(f"Exception stopping hotspot: {e}")
            return False
    
    def get_connected_devices(self) -> List[Dict[str, str]]:
        """Get list of devices connected to the hotspot"""
        try:
            cmd = 'netsh wlan show hostednetwork'
            result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
            
            devices = []
            lines = result.stdout.split('\n')
            
            for line in lines:
                if 'Station' in line or 'Interface' in line.lower():
                    continue
                
                mac_pattern = r'([0-9A-Fa-f]{2}[:-]){5}([0-9A-Fa-f]{2})'
                if re.search(mac_pattern, line):
                    devices.append({
                        'mac_address': re.search(mac_pattern, line).group(0),
                        'status': 'Connected'
                    })
            
            return devices
            
        except Exception as e:
            print(f"Error getting connected devices: {e}")
            return []
