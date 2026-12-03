"""IT Infrastructure & Server Readiness Audit CLI."""

from __future__ import annotations

import os
import platform
import shutil
from pathlib import Path


def audit_environment(root: Path = Path(".")) -> dict[str, object]:
    disk = shutil.disk_usage(root)
    free_gb = round(disk.free / (1024**3), 2)
    return {
        "hostname": platform.node(),
        "os": platform.system(),
        "cpu_count": os.cpu_count() or 1,
        "free_gb": free_gb,
        "healthy": free_gb > 1.0,
    }


if __name__ == "__main__":
    print(audit_environment())
