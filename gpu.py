import pynvml
from constants import *

def get_gpu_count():
    pynvml.nvmlInit()
    count = pynvml.nvmlDeviceGetCount()
    pynvml.nvmlShutdown()
    return count

def get_gpu_list():
    count = get_gpu_count()
    gpus = []
    for i in range(0, count):
        gpu = GPU(i+1)
        gpus.append(gpu)
    return gpus

class GPU:
    def __init__(self, index):
        pynvml.nvmlInit()
        self._initialized = True
        handle = pynvml.nvmlDeviceGetHandleByIndex(0)  # Get handle for the first GPU
        self.gpu = handle if handle else None # Get the first GPU if it exists, otherwise set to None
        self.__index = index
        self.peak_temp = float("-inf")
        self.temp_his = []

    def get_index(self):
        return self.__index

    def get_name(self):
        if get_gpu_count() == 1:
            return "GPU Temp:"
        else:
            return f"GPU{self.__index} Temp:"

    def get_temp(self):
        temp = pynvml.nvmlDeviceGetTemperature(self.gpu, pynvml.NVML_TEMPERATURE_GPU) if self.gpu else None
        #update peak
        if temp > self.peak_temp:
            self.peak_temp = temp
        #update history
        if len(self.temp_his) >= 1000:
            self.temp_his.pop(0)
        self.temp_his.append(temp)
        return temp

    def get_max_temp(self):
        return pynvml.nvmlDeviceGetTemperatureThreshold(self.gpu, pynvml.NVML_TEMPERATURE_THRESHOLD_GPU_MAX) if self.gpu else None#max operation temperature

    def get_slowdown_temp(self):
        return pynvml.nvmlDeviceGetTemperatureThreshold(self.gpu, pynvml.NVML_TEMPERATURE_THRESHOLD_SLOWDOWN) if self.gpu else None

    def get_shutdown_temp(self):
        return pynvml.nvmlDeviceGetTemperatureThreshold(self.gpu, pynvml.NVML_TEMPERATURE_THRESHOLD_SHUTDOWN) if self.gpu else None

    def get_colour(self):
        temp = self.get_temp()
        if temp is None:
            return UNKN_TXT  # Unknown temperature
        elif temp < self.get_max_temp():
            return STD_TXT
        elif self.get_max_temp() <= temp < self.get_slowdown_temp():
            return WAR_TXT
        elif self.get_slowdown_temp() <= temp < self.get_shutdown_temp():
            return CRIT_TXT
        else:
            return "blue"

    def get_peak_temp(self):
        return self.peak_temp

    def get_avg_temp(self):
        total = 0
        div = len(self.temp_his)
        for num in self.temp_his:
            total += num
        return total/div

    def __close__(self):
        if self._initialized:
            pynvml.nvmlShutdown()
            self._initialized = False