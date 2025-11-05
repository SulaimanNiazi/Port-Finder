MAX_PORTS = 1000

from psutil import net_connections
from serial import Serial, SerialException
from serial.tools.list_ports import comports

def get_busy_ports():
    used_ports = set()
    for conn in net_connections():
        if conn.laddr:
            used_ports.add(conn.laddr.port)
    return sorted(used_ports)

def get_free_ports(start=1, end=MAX_PORTS):
    busy = get_busy_ports()
    free = []
    for port in range(start, end + 1):
        if port not in busy:
            free.append(port)
    return free

def list_com_ports():
    ports = comports()
    com_list = []
    for port in ports:
        com_list.append({
            "device": port.device,
            "description": port.description,
            "hwid": port.hwid
        })
    return com_list

def com_port_in_use(port_name):
    "Returns True if port is in use or inaccessible"
    try:
        s = Serial(port_name)
        s.close()
        return False
    except (OSError, SerialException):
        return True 

if __name__ == "__main__":
    busy_ports = get_busy_ports()
    amount = len(busy_ports)
    print(f"Busy ports ({amount}):")
    print(busy_ports[:MAX_PORTS], "..." if amount>MAX_PORTS else "")

    free_ports = get_free_ports()
    print(f"\nFree ports (1-{MAX_PORTS}):")
    print(free_ports)

    com_ports = list_com_ports()
    if not com_ports:
        print("\nNo COM ports found.")
    else:
        print("\nDetected COM ports:")
        for p in com_ports:
            print("\nPort:       ", p['device'])
            print("Status:     ", "IN USE" if com_port_in_use(p["device"]) else "FREE")
            print("HWID:       ", p['hwid'])
            print("Description:",p['description'])