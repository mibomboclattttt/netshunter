"""
JSON logging module for traffic data
"""
import json
import os
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Any


class TrafficLogger:
    """Logs traffic data to JSON files"""
    
    def __init__(self, log_dir: str = "traffic_logs"):
        self.log_dir = Path(log_dir)
        self.log_dir.mkdir(exist_ok=True)
        self.current_session = None
        self.session_data = {
            'session_start': None,
            'session_end': None,
            'hotspot_ssid': None,
            'devices': {}
        }
    
    def start_session(self, ssid: str):
        """Start a logging session"""
        self.session_data['session_start'] = datetime.now().isoformat()
        self.session_data['hotspot_ssid'] = ssid
        self.current_session = datetime.now().strftime("%Y%m%d_%H%M%S")
        print(f"Session started: {self.current_session}")
    
    def end_session(self):
        """End the current logging session"""
        self.session_data['session_end'] = datetime.now().isoformat()
        if self.current_session:
            self.save_session()
    
    def save_session(self):
        """Save the current session to a JSON file"""
        if not self.current_session:
            return
        
        filename = self.log_dir / f"traffic_log_{self.current_session}.json"
        
        try:
            with open(filename, 'w') as f:
                json.dump(self.session_data, f, indent=2)
            print(f"Session saved to: {filename}")
            return str(filename)
        except Exception as e:
            print(f"Error saving session: {e}")
            return None
    
    def get_summary(self) -> Dict[str, Any]:
        """Get a summary of the current session"""
        summary = {
            'session_start': self.session_data['session_start'],
            'session_end': self.session_data['session_end'],
            'hotspot_ssid': self.session_data['hotspot_ssid'],
            'total_devices': len(self.session_data['devices']),
            'devices': {}
        }
        
        return summary
