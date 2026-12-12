import psutil

class Motherboard:
    def get_ram_usage(self):
        return psutil.virtual_memory().percent

    def get_disk_usage(self):
        return psutil.disk_usage('/').percent

    def get_network_speed(self):
        net_io = psutil.net_io_counters()
        return net_io.bytes_sent + net_io.bytes_recv

    def get_main_ssd_temp(self):
        temps = psutil.sensors_temperatures()
        return temps['nvme'][0].current if 'nvme' in temps else None

    def get_secondary_ssd_temp(self):
        temps = psutil.sensors_temperatures()
        return temps['nvme'][1].current if 'nvme' in temps and len(temps['nvme']) > 1 else None

    def get_ethernet_controller_temp(self):
        temps = psutil.sensors_temperatures()
        return temps['r8169_0_f00:00'][0].current if 'r8169_0_f00:00' in temps else None