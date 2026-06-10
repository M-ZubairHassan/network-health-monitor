import socket


def scan_common_ports(host, ports):
    results = {}

    for port in ports:
        results[port] = scan_port(host, port)

    return results


def scan_port(host, port):
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.settimeout(1)
            connection_result = sock.connect_ex((host, port))

        if connection_result == 0:
            return "Open"

        return "Closed"
    except OSError:
        return "Error"
