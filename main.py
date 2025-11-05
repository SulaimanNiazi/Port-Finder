import psutil
import serial
import serial.tools.list_ports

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

def list_com_ports():
    ports = serial.tools.list_ports.comports()
    com_list = []
    for port in ports:
        com_list.append({
            "device": port.device,
            "description": port.description,
            "hwid": port.hwid
        })
    return com_list

def check_com_port_usage(port_name):
    try:
        s = serial.Serial(port_name)
        s.close()
        return False  # Not in use
    except (OSError, serial.SerialException):
        return True   # In use or not accessible

if __name__ == "__main__":
    used_ports = get_used_ports()
    print(f"Ports in use ({len(used_ports)}):")
    print(sorted(used_ports))

    free_ports = get_free_ports(1, 1024)
    print(f"\nFree ports (1–1024):")
    print(free_ports)

    com_ports = list_com_ports()
    if not com_ports:
        print("\nNo COM ports found.")
    else:
        print("\nDetected COM ports:")
        for p in com_ports:
            in_use = check_com_port_usage(p["device"])
            status = "IN USE" if in_use else "FREE"
            print(f"  {p['device']:<6}  {status:<7}  {p['description']}")
