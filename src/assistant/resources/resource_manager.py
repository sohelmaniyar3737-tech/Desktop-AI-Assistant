
import psutil


class ResourceManager:

    def __init__(self, warning_threshold=80, critical_threshold=90):
        self.warning_threshold = warning_threshold
        self.critical_threshold = critical_threshold

    def get_system_stats(self):
        memory = psutil.virtual_memory()

        ram_percent = memory.percent

        if ram_percent >= self.critical_threshold:
            status = "CRITICAL"
        elif ram_percent >= self.warning_threshold:
            status = "WARNING"
        else:
            status = "NORMAL"

        return {
            "cpu_percent": psutil.cpu_percent(interval=0.1),
            "ram_total_gb": round(memory.total / (1024 ** 3), 2),
            "ram_used_gb": round(memory.used / (1024 ** 3), 2),
            "ram_available_gb": round(memory.available / (1024 ** 3), 2),
            "ram_percent": ram_percent,
            "status": status,
        }
