import GPUtil
import psutil

gpu = GPUtil.getGPUs()[0]  # Get the first GPU

gpu_colour_selector = lambda temp, slowdown, shutdown, max_temp: (
    "black" if temp < max_temp else
    "yellow" if max_temp <= temp < slowdown else
    "red" if slowdown <= temp < shutdown else
    "blue"  # Default case (should not occur with valid thresholds)
)

def cpu_colour_selector(temp=None):
    if temp is None:
        return "black"  # Default color if no temperature is provided
    else:
        if temp < 60:
            return "black"
        elif 60 <= temp < 80:
            return "yellow"
        elif 80 <= temp < 90:
            return "red"
        else:
            return "blue"  # Default case (should not occur with valid thresholds)