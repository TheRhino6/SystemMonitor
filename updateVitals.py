import psutil

def updateVitals():
    cpu_usage = psutil.cpu_percent(interval=1)
    ram_usage = psutil.virtual_memory().percent
    disk_usage = psutil.disk_usage('/').percent

    vitals = {
        'CPU Usage': cpu_usage,
        'RAM Usage': ram_usage,
        'Disk Usage': disk_usage
    }

    return vitals