import socket

def scan_ports(target, start_port=1, end_port=1024):
    try:
        # Resolve domain to IP
        target_ip = socket.gethostbyname(target)
        print(f"\n[+] Scanning target: {target_ip}")
        print("[+] Scanning ports...\n")

        open_ports = []

        for port in range(start_port, end_port + 1):
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.settimeout(0.5)

            result = s.connect_ex((target_ip, port))
            if result == 0:
                print(f"[OPEN] Port {port}")
                open_ports.append(port)

            s.close()

        print("\n[+] Scan completed")
        print(f"[+] Open ports found: {len(open_ports)}")

    except socket.gaierror:
        print("[-] Error: Hostname could not be resolved")
    except KeyboardInterrupt:
        print("\n[-] Scan interrupted by user")
    except Exception as e:
        print(f"[-] Error: {e}")


if __name__ == "__main__":
    target = input("Enter target IP or domain: ")
    scan_ports(target)
