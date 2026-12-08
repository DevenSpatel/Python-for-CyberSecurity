import socket

def port_scanner(target, ports):
    print(f"Scanning {target}....")
    open_ports = []

    for port in ports:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        socket.setdefaulttimeout(1)

        result = s.connect_ex((target, port))

        if result == 0:
            print(f"Port {port} is open")
            open_ports.append(port)

        s.close()

    if not open_ports:
        print("No ports are open on this target")

target_ip = "127.0.0.1"
ports_to_scan = [22,80,443]

port_scanner(target_ip, ports_to_scan)