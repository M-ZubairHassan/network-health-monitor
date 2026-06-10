from datetime import datetime
from pathlib import Path


def save_log(lines):
    project_root = Path(__file__).resolve().parent.parent
    log_folder = project_root / "logs"
    log_folder.mkdir(exist_ok=True)

    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    log_path = log_folder / f"network_report_{timestamp}.txt"

    content = "\n".join(lines)
    log_path.write_text(content, encoding="utf-8")

    return log_path
