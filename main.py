from network_tools.ip_info import get_hostname, get_local_ip
from network_tools.logger import save_log
from network_tools.ping_check import check_host, ping_host
from network_tools.port_scanner import scan_common_ports


HOSTS_TO_TEST = ["google.com", "cloudflare.com", "github.com"]
PORTS_TO_SCAN = [22, 53, 80, 443, 8080]


def print_section(title):
    print()
    print(title)
    print("-" * len(title))


def main():
    lines = []

    header = "Network Health Monitor"
    print(header)
    print("=" * len(header))
    lines.append(header)

    hostname = get_hostname()
    local_ip = get_local_ip()

    system_info = [
        f"Hostname: {hostname}",
        f"Local IP: {local_ip}",
    ]

    print_section("System Information")
    for item in system_info:
        print(item)
        lines.append(item)

    print_section("Internet Connectivity")
    lines.append("Internet Connectivity")
    for host in HOSTS_TO_TEST:
        is_online = check_host(host)
        status = "Online" if is_online else "Offline"
        result = f"{host}: {status}"
        print(result)
        lines.append(result)

    print_section("Ping Test")
    lines.append("Ping Test")
    for host in HOSTS_TO_TEST:
        result = ping_host(host)
        print(result)
        lines.append(result)

    print_section("Common Port Scan")
    lines.append("Common Port Scan")
    port_results = scan_common_ports("127.0.0.1", PORTS_TO_SCAN)
    for port, status in port_results.items():
        result = f"Port {port}: {status}"
        print(result)
        lines.append(result)

    log_path = save_log(lines)
    print()
    print(f"Results saved to: {log_path}")


if __name__ == "__main__":
    main()
