import psutil
from constants import *

class Motherboard:
    def get_ram_usage(self):
        return psutil.virtual_memory().percent

    def get_disk_usage(self):
        return psutil.disk_usage('/').percent

    def get_network_speed(self):
        net_io = psutil.net_io_counters()
        return net_io.bytes_sent + net_io.bytes_recv

    def get_ethernet_controller_temp(self):
        temps = psutil.sensors_temperatures()
        return temps['r8169_0_f00:00'][0].current if 'r8169_0_f00:00' in temps else None

    def get_ethernet_controller_high_temp(self):
        temps = psutil.sensors_temperatures()
        return temps['r8169_0_f00:00'][0].high if 'r8169_0_f00:00' in temps else None

    def get_ethernet_controller_critical_temp(self):
        temps = psutil.sensors_temperatures()
        return temps['r8169_0_f00:00'][0].critical if 'r8169_0_f00:00' in temps else None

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