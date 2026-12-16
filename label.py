from tkinter import *
from tkinter import ttk
from cpu import CPU
from gpu import *
from hardware import *
from constants import *

# Create list while creating objects
def create_hardware_list():
    hardware = {}
    cpu = CPU()
    gpus = get_gpu_list()
    ssds = get_ssd_list()
    motherboard = Motherboard()
    hardware["cpu"] = cpu
    hardware["motherboard"] = motherboard
    hardware["GPUs"] = gpus
    hardware["SSDs"] = ssds
    return hardware


# Create labels for CPU, RAM, Disk, Network, and GPU
def label_create(frm, hardware):
    label_list = {}
    row_count = 1
    for comp in hardware:
        if comp == "cpu":
            ttk.Label(frm, text="CPU Usage:").grid(column=0, row=row_count)
            cpu_label = ttk.Label(frm, text="0%")
            cpu_label.grid(column=1, row=row_count)
            cpu_usage = {"label": cpu_label, "method": hardware["cpu"].get_usage, "unit": "%", "colour": STD_TXT}
            cpu_peak_label = ttk.Label(frm, text="0%")
            cpu_peak_label.grid(column=2, row=row_count)
            cpu_peak_usage = {"label":cpu_peak_label, "method": hardware["cpu"].get_peak_usage, "unit": "%"}
            cpu_avg_label = ttk.Label(frm, text="0%")
            cpu_avg_label.grid(column=3, row=row_count)
            cpu_avg_usage = {"label":cpu_avg_label, "method": hardware["cpu"].get_avg_usage, "unit": "%"}
            label_list["CPU_Usage"] = (cpu_usage, cpu_peak_usage, cpu_avg_usage)
            row_count += 1

            ttk.Label(frm, text="CPU temp:").grid(column=0, row=row_count)
            cputz_label = ttk.Label(frm, text="0°C")
            cputz_label.grid(column=1, row=row_count)
            cpu_temp = {"label": cputz_label, "method": hardware["cpu"].get_temp, "unit": "°C", "colour": hardware["cpu"].get_colour}
            cputz_peak_label = ttk.Label(frm, text="0°C")
            cputz_peak_label.grid(column=2, row=row_count)
            cpu_peak_temp = {"label": cputz_peak_label, "method": hardware["cpu"].get_peak_temp, "unit": "°C"}
            cputz_avg_label = ttk.Label(frm, text="0°C")
            cputz_avg_label.grid(column=3, row=row_count)
            cpu_avg_temp = {"label":cputz_avg_label, "method": hardware["cpu"].get_avg_temp, "unit": "°C"}
            label_list["CPU_temp"] = (cpu_temp, cpu_peak_temp, cpu_avg_temp)
            row_count += 1

        elif comp == "motherboard":
            ttk.Label(frm, text="RAM Usage:").grid(column=0, row=row_count)
            ram_label = ttk.Label(frm, text="0%")
            ram_label.grid(column=1, row=row_count)
            ram_usage = {"label": ram_label, "method": hardware["motherboard"].get_ram_usage, "unit": "%", "colour": STD_TXT}
            ram_peak_label = ttk.Label(frm, text="0%")
            ram_peak_label.grid(column=2, row=row_count)
            ram_peak = {"label": ram_peak_label, "method": hardware['motherboard'].get_ram_peak, "unit": "%"}
            ram_avg_label = ttk.Label(frm, text="0%")
            ram_avg_label.grid(column=3, row=row_count)
            ram_avg = {"label": ram_avg_label, "method": hardware['motherboard'].get_avg_ram, "unit": "%"}
            label_list["RAM_Usage"] = (ram_usage, ram_peak, ram_avg)
            row_count += 1

            ttk.Label(frm, text="Disk Usage:").grid(column=0, row=row_count)
            disk_label = ttk.Label(frm, text="0%")
            disk_label.grid(column=1, row=row_count)
            disk_usage = {"label": disk_label, "method": hardware["motherboard"].get_disk_usage, "unit": "%", "colour": STD_TXT}
            disk_peak_label = ttk.Label(frm, text="0%")
            disk_peak_label.grid(column=2, row=row_count)
            disk_peak = {"label": disk_peak_label, "method": hardware['motherboard'].get_disk_peak, "unit": "%"}
            disk_avg_label = ttk.Label(frm, text="0%")
            disk_avg_label.grid(column=3, row=row_count)
            disk_avg = {"label": disk_avg_label, "method": hardware['motherboard'].get_avg_disk, "unit": "%"}
            label_list["Disk_usage"] = (disk_usage, disk_peak, disk_avg)
            row_count += 1

            ttk.Label(frm, text="Network Speed:").grid(column=0, row=row_count)
            net_label = ttk.Label(frm, text="0.00 MB/s")
            net_label.grid(column=1, row=row_count)
            net_speed = {"label": net_label, "method": lambda: f"{hardware['motherboard'].get_network_speed() / 1000000:.2f}", "unit": " MB/s", "colour": STD_TXT}
            net_peak_label = ttk.Label(frm, text="0.00 MB/s")
            net_peak_label.grid(column=2, row=row_count)
            net_peak = {"label": net_peak_label, "method": lambda: f"{hardware['motherboard'].get_net_peak() / 1000000:.2f}", "unit": " MB/s"}
            net_avg_label = ttk.Label(frm, text="0.00 MB/s")
            net_avg_label.grid(column=3, row=row_count)
            net_avg = {"label": net_avg_label, "method": lambda: f"{hardware['motherboard'].get_avg_net() / 1000000:.2f}", "unit": " MB/s"}
            label_list["Net_Speed"] = (net_speed, net_peak, net_avg)
            row_count += 1

        elif comp == "GPUs":
            for gpu in hardware["GPUs"]:
                ttk.Label(frm, text=gpu.get_name()).grid(column=0, row=row_count)
                gpu_temp_label = ttk.Label(frm, text="0°C")
                gpu_temp_label.grid(column=1, row=row_count)
                gpu_temp = {"label": gpu_temp_label, "method": gpu.get_temp, "unit": "°C", "colour": gpu.get_colour}
                gpu_peak_temp_label = ttk.Label(frm, text="0°C")
                gpu_peak_temp_label.grid(column=2, row=row_count)
                gpu_peak = {"label": gpu_peak_temp_label, "method": gpu.get_peak_temp, "unit": "°C"}
                gpu_avg_label = ttk.Label(frm, text="0°C")
                gpu_avg_label.grid(column=3, row=row_count)
                gpu_avg_temp = {"label": gpu_avg_label, "method": gpu.get_avg_temp, "unit": "°C"}
                label_list[f"GPU{gpu.get_index()}_Temp"] = (gpu_temp, gpu_peak, gpu_avg_temp)
                row_count += 1

        elif comp == "SSDs":
            for ssd in hardware["SSDs"]:
                ttk.Label(frm, text=ssd.get_name()).grid(column=0, row=row_count)
                ssd_temp_label = ttk.Label(frm, text="0°C")
                ssd_temp_label.grid(column=1, row=row_count)
                ssd_temp = {"label": ssd_temp_label, "method": ssd.get_temp, "unit": "°C", "colour": ssd.get_colour}
                ssd_peak_temp_label = ttk.Label(frm, text="0°C")
                ssd_peak_temp_label.grid(column=2, row=row_count)
                ssd_peak_temp = {"label": ssd_peak_temp_label, "method": ssd.get_peak_temp, "unit": "°C"}
                ssd_avg_label = ttk.Label(frm, text="0°C")
                ssd_avg_label.grid(column=3, row=row_count)
                ssd_avg_temp = {"label": ssd_avg_label, "method": ssd.get_avg_temp, "unit": "°C"}
                label_list[f"SSD{ssd.get_index()}_Temp"] = (ssd_temp, ssd_peak_temp, ssd_avg_temp)
                row_count += 1

    return (label_list, row_count)

# Function to refresh the vitals in the GUI
def update_vitals(labels):
    for part in labels.values():
        current = part[0]
        colour = current["colour"]() if callable(current["colour"]) else current["colour"]
        current["label"].config(text=f"{current['method']()}{current['unit']}", foreground=colour)

        peak = part[1]
        peak["label"].config(text=f"{peak['method']()}{peak['unit']}")

        avg = part[2]
        avg_value = avg['method']()
        avg["label"].config(text=f"{float(avg_value):.2f}{avg['unit']}")