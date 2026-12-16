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
        self.ram_his = []
        self.disk_his = []
        self.net_his = []

    def get_ram_usage(self):
        usage = psutil.virtual_memory().percent
        #update peak
        if usage > self.ram_peak:
            self.ram_peak = usage
        #update history
        if len(self.ram_his) >= 1000:
            self.ram_his.pop(0)
        self.ram_his.append(usage)
        return usage

    def get_disk_usage(self):
        usage = psutil.disk_usage('/').percent
        if usage > self.disk_peak:
                self.disk_peak = usage
        #update history
        if len(self.disk_his) >= 1000:
            self.disk_his.pop(0)
        self.disk_his.append(usage)
        return usage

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
        if len(self.net_his) >= 1000:
            self.net_his = speed
        self.net_his.append(speed)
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
        return self.ram_peak

    def get_disk_peak(self):
        return self.disk_peak

    def get_net_peak(self):
        return self.net_peak

    def get_avg_ram(self):
        total = 0
        div = len(self.ram_his)
        for num in self.ram_his:
            total += num
        return total/div

    def get_avg_disk(self):
        total = 0
        div = len(self.disk_his)
        for num in self.disk_his:
            total += num
        return total/div

    def get_avg_net(self):
        total = 0
        div = len(self.net_his)
        for num in self.net_his:
            total += num
        return total/div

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
        self.temp_his = []

    def get_index(self):
        return self.__index

    def get_name(self):
        return f"SSD{self.__index} Temp:"

    def get_temp(self):
        temps = psutil.sensors_temperatures()
        temp =  temps['nvme'][self.__sys_ind].current if 'nvme' in temps else None
        #update peak
        if temp > self.peak_temp:
            self.peak_temp = temp#
        #update history
        if len(self.temp_his) >= 1000:
            self.temp_his.pop(0)
        self.temp_his.append(temp)
        return temp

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
        return self.peak_temp

    def get_avg_temp(self):
        total = 0
        div = len(self.temp_his)
        for num in self.temp_his:
            total += num
        return total/div