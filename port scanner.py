import socket
import sys
from datetime import datetime

def scan_port(host, port):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1)
        result = sock.connect_ex((host, port))
        sock.close()
        return result == 0
    except socket.gaierror:
        print(f"Hostname {host} could not be resolved")
        sys.exit()
    except socket.error:
        print(f"Could not connect to {host}")
        sys.exit()

def main():
    host = input("Enter target host or IP: ")
    start_port = int(input("Enter start port (default 1): ") or 1)
    end_port = int(input("Enter end port (default 1024): ") or 1024)
    
    print(f"\nScanning {host} from port {start_port} to {end_port}")
    print("Starting scan at " + str(datetime.now()))
    
    open_ports = []
    for port in range(start_port, end_port + 1):
        if scan_port(host, port):
            open_ports.append(port)
            print(f"Port {port}: Open")
    
    print(f"\nScan completed at {datetime.now()}")
    print(f"Open ports: {open_ports}")

if __name__ == "__main__":
    main()