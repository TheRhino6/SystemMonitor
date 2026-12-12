import pynvml

class GPU:
    def __init__(self):
        pynvml.nvmlInit()
        self._initialized = True
        handle = pynvml.nvmlDeviceGetHandleByIndex(0)  # Get handle for the first GPU
        self.gpu = handle if handle else None # Get the first GPU if it exists, otherwise set to None

    def get_temp(self):
        return pynvml.nvmlDeviceGetTemperature(self.gpu, pynvml.NVML_TEMPERATURE_GPU) if self.gpu else None

    def get_max_temp(self):
        return pynvml.nvmlDeviceGetTemperatureThreshold(self.gpu, pynvml.NVML_TEMPERATURE_THRESHOLD_GPU_MAX) if self.gpu else None#max operation temperature

    def get_slowdown_temp(self):
        return pynvml.nvmlDeviceGetTemperatureThreshold(self.gpu, pynvml.NVML_TEMPERATURE_THRESHOLD_SLOWDOWN) if self.gpu else None

    def get_shutdown_temp(self):
        return pynvml.nvmlDeviceGetTemperatureThreshold(self.gpu, pynvml.NVML_TEMPERATURE_THRESHOLD_SHUTDOWN) if self.gpu else None

    def get_colour(self):
        temp = self.get_temp()
        if temp is None:
            return "grey"  # Unknown temperature
        elif temp < self.get_max_temp():
            return "black"
        elif self.get_max_temp() <= temp < self.get_slowdown_temp():
            return "yellow"
        elif self.get_slowdown_temp() <= temp < self.get_shutdown_temp():
            return "red"
        else:
            return "blue"

    def __close__(self):
        if self._initialized:
            pynvml.nvmlShutdown()
            self._initialized = False