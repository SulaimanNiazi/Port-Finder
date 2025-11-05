import psutil

def get_used_ports():
    used_ports = set()
    for conn in psutil.net_connections():
        if conn.laddr:
            used_ports.add(conn.laddr.port)
    return used_ports

def get_free_ports(start=1, end=1024):
    used = get_used_ports()
    free = []
    for port in range(start, end + 1):
        if port not in used:
            free.append(port)
    return free

if __name__ == "__main__":
    used_ports = get_used_ports()
    print(f"Ports in use ({len(used_ports)}):")
    print(sorted(used_ports))

    free_ports = get_free_ports(1, 1024)
    print(f"\nFree ports (1–1024):")
    print(free_ports)
