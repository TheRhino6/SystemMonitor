import psutil
import GPUtil

def updateVitals():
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
    #print (f"CPU GPU temp: {temps['amdgpu'][0].current}")
    #print (f"CPU control temp: {temps['k10temp'][0].current}")
    #print (f"CPU chip temps: {temps['k10temp'][1].current}, {temps['k10temp'][2].current}")
    #print (f"Various sensor temps: {temps['gigabyte_wmi']}")

    gpus = GPUtil.getGPUs()
    gpu_vitals = {}
    for gpu in gpus:
        #print (f"{gpu.name}: {gpu.temperature}°C, {gpu.load*100}% load, {gpu.memoryUsed}MB used of {gpu.memoryTotal}MB total")
        gpu_vitals[gpu.name] = {gpu.temperature}


    cpu_vitals = {
        'CPU Usage': cpu_usage,
        'RAM Usage': ram_usage,
        'Disk Usage': disk_usage,
        'Network Speed': net_speed,
        'CPU Thermal Zone': cpu_cont,
        'CPU Chip 1 Temp': cpu_chip1,
        'CPU Chip 2 Temp': cpu_chip2,
    }

    vitals = cpu_vitals | gpu_vitals
    print (vitals)

    return vitals