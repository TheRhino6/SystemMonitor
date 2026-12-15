import time

import psutil
from constants import *

class Motherboard:
    def __init__(self):
        self.ram_peak = float('-inf')
        self.disk_peak = float('-inf')
        self.net_peak = float('-inf')
        self._last_network_bytes = None
        self._last_network_sample_time = None

    def get_ram_usage(self):
        return psutil.virtual_memory().percent

    def get_disk_usage(self):
        return psutil.disk_usage('/').percent

    def get_network_speed(self):
        net_io = psutil.net_io_counters()
        total_bytes = net_io.bytes_sent + net_io.bytes_recv
        sample_time = time.monotonic()

        if self._last_network_bytes is None:
            speed = 0.0
        else:
            elapsed = sample_time - self._last_network_sample_time
            speed = max(0.0, (total_bytes - self._last_network_bytes) / elapsed) if elapsed > 0 else 0.0

        self._last_network_bytes = total_bytes
        self._last_network_sample_time = sample_time
        if speed > self.net_peak:
            self.net_peak = speed
        return speed

    def get_ethernet_controller_temp(self):
        temps = psutil.sensors_temperatures()
        return temps['r8169_0_f00:00'][0].current if 'r8169_0_f00:00' in temps else None

    def get_ethernet_controller_high_temp(self):
        temps = psutil.sensors_temperatures()
        return temps['r8169_0_f00:00'][0].high if 'r8169_0_f00:00' in temps else None

    def get_ethernet_controller_critical_temp(self):
        temps = psutil.sensors_temperatures()
        return temps['r8169_0_f00:00'][0].critical if 'r8169_0_f00:00' in temps else None

    def get_ram_peak(self):
        usage = self.get_ram_usage()
        if usage > self.ram_peak:
            self.ram_peak = usage
        return self.ram_peak

    def get_disk_peak(self):
        usage = self.get_disk_usage()
        if usage > self.disk_peak:
            self.disk_peak = usage
        return self.disk_peak

    def get_net_peak(self):
        return self.net_peak

def get_ssd_list():
    ssds = []
    temps = psutil.sensors_temperatures()
    i = 1
    sys_ind = 0
    for sensor in temps['nvme']:
        if sensor.label == 'Composite':
            ssd = SSD(i, sys_ind)
            ssds.append(ssd)
            i += 1
        sys_ind += 1
    return ssds

class SSD:
    def __init__(self, index, sys_ind):
        self.__index = index
        self.__sys_ind = sys_ind
        self.peak_temp = float('-inf')

    def get_index(self):
        return self.__index

    def get_name(self):
        return f"SSD{self.__index} Temp:"

    def get_temp(self):
        temps = psutil.sensors_temperatures()
        return temps['nvme'][self.__sys_ind].current if 'nvme' in temps else None

    def get_high_temp(self):
        temps = psutil.sensors_temperatures()
        return temps['nvme'][self.__sys_ind].high if 'nvme' in temps else None

    def get_critical_temp(self):
        temps = psutil.sensors_temperatures()
        return temps['nvme'][self.__sys_ind].critical if 'nvme' in temps else None

    def get_colour(self):
        temp = self.get_temp()
        if temp is None:
            return UNKN_TXT
        elif temp < self.get_high_temp():
            return STD_TXT
        elif self.get_high_temp() <= temp < self.get_critical_temp():
            return WAR_TXT
        elif self.get_critical_temp() <= temp:
            return CRIT_TXT
        else:
            return ERR_TXT

    def get_peak_temp(self):
        temp = self.get_temp()
        if temp > self.peak_temp:
            self.peak_temp = temp
        return self.peak_temp