import psutil
from pathlib import Path
from constants import *

def detect_cpu_family():
    model_path = Path("/proc/device-tree/model")
    if model_path.exists():
        model = model_path.read_text(errors="replace").rstrip("\0").lower()
        if "raspberry pi" in model:
            return "raspberry_pi"

    cpuinfo_path = Path("/proc/cpuinfo")
    if cpuinfo_path.exists():
        fields = {}
        for line in cpuinfo_path.read_text(errors="replace").splitlines():
            if ":" in line:
                key, value = line.split(":", 1)
                fields.setdefault(key.strip().lower(), value.strip().lower())

        vendor = fields.get("vendor_id")
        if vendor == "genuineintel":
            return "intel"
        if vendor == "authenticamd":
            return "amd"

    return "unknown"

class CPU:
    def __init__(self):
        self.family = detect_cpu_family()
        self.log_cpus = psutil.cpu_count(logical=True)
        self.phys_cores = psutil.cpu_count(logical=False)
        self.freq = psutil.cpu_freq()
        self.peak_usage = float("-inf")
        self.peak_temp = float("-inf")

    def get_usage(self):
        usage = psutil.cpu_percent(interval=None)
        if usage > self.peak_usage:
            self.peak_usage = usage
        return usage

    def get_temp(self):
        temps = psutil.sensors_temperatures()
        if self.family == "raspberry_pi":
            return temps.get("cpu_thermal", [None])[0].current if "cpu_thermal" in temps else None
        elif self.family == "amd":
            return temps.get("k10temp", [None])[0].current if "k10temp" in temps else None
        elif self.family == "intel":
            return temps.get("coretemp", [None])[0].current if "coretemp" in temps else None
        else:
            return temps.get("acpitz", [None])[0].current if "acpitz" in temps else None

    def get_colour(self):
        temp = self.get_temp()
        if temp is None:
            return UNKN_TXT  # Unknown temperature
        elif temp < 70:
            return STD_TXT
        elif 70 <= temp < 80:
            return WAR_TXT
        elif 80 <= temp < 90:
            return CRIT_TXT
        else:
            return ERR_TXT

    def get_peak_temp(self):
        temp = self.get_temp()
        if temp > self.peak_temp:
            self.peak_temp = temp
        return self.peak_temp

    def get_peak_usage(self):
        return self.peak_usage
