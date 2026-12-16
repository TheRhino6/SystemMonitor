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
        self.usage_his = []
        self.temp_his = []

    def get_usage(self):
        usage = psutil.cpu_percent(interval=None)
        #update peak
        if usage > self.peak_usage:
            self.peak_usage = usage
        #update history
        if len(self.usage_his) >= 1000:
            self.usage_his.pop(0)
        self.usage_his.append(usage)
        return usage

    def get_temp(self):
        temps = psutil.sensors_temperatures()
        if self.family == "raspberry_pi":
            temp = temps.get("cpu_thermal", [None])[0].current if "cpu_thermal" in temps else None
        elif self.family == "amd":
            temp = temps.get("k10temp", [None])[0].current if "k10temp" in temps else None
        elif self.family == "intel":
            temp = temps.get("coretemp", [None])[0].current if "coretemp" in temps else None
        else:
            temp = temps.get("acpitz", [None])[0].current if "acpitz" in temps else None
        #update peak
        if temp > self.peak_temp:
            self.peak_temp = temp
        #update history
        if len(self.temp_his) >= 1000:
            self.temp_his.pop(0)
        self.temp_his.append(temp)
        return temp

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
        return self.peak_temp

    def get_peak_usage(self):
        return self.peak_usage

    def get_avg_temp(self):
        total = 0
        div = len(self.temp_his)
        for num in self.temp_his:
            total += num
        return total/div

    def get_avg_usage(self):
        total = 0
        div = len(self.usage_his)
        for num in self.usage_his:
            total += num
        return total/div
