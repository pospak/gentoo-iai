import time
import os
import re
import subprocess as sb

class Wifi:
    def start_service(self):
        start_service = sb.run(["rc-service","start","iwd"])
        if start_service.stderr:
            return False
        else:
            return True
      
    def get_wifi_adapter(self):
        task = sb.run(["iwctl","station","list"],capture_output=True,text=True)
        raw = task.stdout
        lines = raw.split('\n')
        interfaces = []        
        for line in lines:
           
            clean_line = re.sub(r'\x1b\[[0-9;]*m', '', line).strip()
        
       
            if "Devices in Station Mode" in clean_line or "Name" in clean_line or"----" in clean_line or not clean_line:
                continue
            parts = clean_line.split()
            interface = parts[0]
            if interface:
                interfaces.append(interface)
        if interfaces:
            return interfaces
        else:
            return False
        
    def get_networks(self,adapter):
        
     
        sb.run(["iwctl", "station", adapter, "scan"], check=False)
    
       
        time.sleep(2)
    
        
        result = sb.run(
            ["iwctl", "station", adapter, "get-networks"], 
            capture_output=True, 
            text=True
        )
    
        raw_output = result.stdout
        networks = []

        lines = raw_output.split('\n')
    
        for line in lines:
           
            clean_line = re.sub(r'\x1b\[[0-9;]*m', '', line).strip()
        
         
            if "Available networks" in clean_line or "Security" in clean_line or "----" in clean_line or not clean_line:
                continue
            
            
            parts = clean_line.split()
            if parts:
                ssid = parts[0]
              
                if ssid != ">": 
                    networks.append(ssid)
                elif len(parts) > 1:
                    networks.append(parts[1])

        
        return list(set(networks))
    def connect(self,adapter, ssid, password):
        print(f"Connecting to {ssid}...")
    
    # iwctl umí parametr --passphrase, takže to tam pošleme rovnou!
        cmd = ["iwctl", "--passphrase", password, "station", adapter, "connect", ssid]
    
        try:
            sb.run(cmd, check=True, timeout=15)
            return True
        except sb.CalledProcessError:
            return False
        except sb.TimeoutExpired:
            print("it take too long")
            return False