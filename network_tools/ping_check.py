import platform
import subprocess


def _ping_command(host, count):
    system_name = platform.system().lower()

    if system_name == "windows":
        return ["ping", "-n", str(count), host]

    return ["ping", "-c", str(count), host]


def check_host(host):
    command = _ping_command(host, 1)

    try:
        result = subprocess.run(
            command,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            text=True,
            timeout=5,
        )
        return result.returncode == 0
    except (subprocess.SubprocessError, FileNotFoundError):
        return False


def ping_host(host):
    command = _ping_command(host, 4)

    try:
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            timeout=10,
        )
    except (subprocess.SubprocessError, FileNotFoundError):
        return f"{host}: Ping command failed"

    if result.returncode != 0:
        return f"{host}: No response"

    average_time = _extract_average_ping(result.stdout)
    if average_time:
        return f"{host}: {average_time} ms average"

    return f"{host}: Response received"


def _extract_average_ping(output):
    for line in output.splitlines():
        if "min/avg/max" in line:
            values = line.split("=")[-1].strip().split("/")
            if len(values) >= 2:
                return values[1]

        if "Average =" in line:
            return line.split("Average =")[-1].replace("ms", "").strip()

    return None
