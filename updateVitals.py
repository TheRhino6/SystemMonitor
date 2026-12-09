import psutil
import pynvml


def updateVitals():
    pynvml.nvmlInit()
    cpu_usage = psutil.cpu_percent(interval=None)
    ram_usage = psutil.virtual_memory().percent
    disk_usage = psutil.disk_usage('/').percent
    net_speed = psutil.net_io_counters().bytes_sent + psutil.net_io_counters().bytes_recv
    temps = psutil.sensors_temperatures()
    cpu_cont = temps['k10temp'][0].current
    cpu_chip1 = temps['k10temp'][1].current
    cpu_chip2 = temps['k10temp'][2].current
    #print (f"CPU Usage: {cpu_usage}%, RAM Usage: {ram_usage}%, Disk Usage: {disk_usage}%, Network Speed: {net_speed/1000000} megabytes/sec")
    #print (f"CPU Thermal Zone: {temps['acpitz'][0].current}")
    #print (f"Ethernet controller temp: {temps['r8169_0_f00:00'][0].current}")
    #print (f"Linux housing SSD drive temp: {temps['nvme'][0].current}")
    #print (f"Linux SSD drive temp: {temps['nvme'][1].current}")
    #print (f"CPU GPU temp: {temps['amdgpu']}")
    #print (f"CPU control temp: {temps['k10temp']}")
    #print (f"CPU chip temps: {temps['k10temp']}, {temps['k10temp']}")
    #print (f"Various sensor temps: {temps['gigabyte_wmi']}")

    handle = pynvml.nvmlDeviceGetHandleByIndex(0)  # Get handle for the first GPU
    gpu_temp = pynvml.nvmlDeviceGetTemperature(handle, pynvml.NVML_TEMPERATURE_GPU)
    #print (gpu_temp)

    vitals = {
        'CPU Usage': cpu_usage,
        'RAM Usage': ram_usage,
        'Disk Usage': disk_usage,
        'Network Speed': net_speed,
        'CPU': cpu_cont,
        'CPU Chip 1 Temp': cpu_chip1,
        'CPU Chip 2 Temp': cpu_chip2,
        'GPU Temp': gpu_temp
    }

    #print (vitals)
    pynvml.nvmlShutdown()
    return vitals