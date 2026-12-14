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
    row_count = 0
    for comp in hardware:
        if comp == "cpu":
            ttk.Label(frm, text="CPU Usage:").grid(column=0, row=row_count)
            cpu_label = ttk.Label(frm, text="0%")
            cpu_label.grid(column=1, row=row_count)
            cpu_usage = {"label": cpu_label, "method": hardware["cpu"].get_usage, "unit": "%", "colour": STD_TXT}
            label_list["CPU_Usage"] = cpu_usage
            row_count += 1

            ttk.Label(frm, text="CPU:").grid(column=0, row=row_count)
            cputz_label = ttk.Label(frm, text="0°C")
            cputz_label.grid(column=1, row=row_count)
            cpu_temp = {"label": cputz_label, "method": hardware["cpu"].get_temp, "unit": "°C", "colour": hardware["cpu"].get_colour}
            label_list["CPU_temp"] = cpu_temp
            row_count += 1

        elif comp == "motherboard":
            ttk.Label(frm, text="RAM Usage:").grid(column=0, row=row_count)
            ram_label = ttk.Label(frm, text="0%")
            ram_label.grid(column=1, row=row_count)
            ram_usage = {"label": ram_label, "method": hardware["motherboard"].get_ram_usage, "unit": "%", "colour": STD_TXT}
            label_list["RAM_Usage"] = ram_usage
            row_count += 1

            ttk.Label(frm, text="Disk Usage:").grid(column=0, row=row_count)
            disk_label = ttk.Label(frm, text="0%")
            disk_label.grid(column=1, row=row_count)
            disk_usage = {"label": disk_label, "method": hardware["motherboard"].get_disk_usage, "unit": "%", "colour": STD_TXT}
            label_list["Disk_usage"] = disk_usage
            row_count += 1

            ttk.Label(frm, text="Network Speed:").grid(column=0, row=row_count)
            net_label = ttk.Label(frm, text="0 bytes/s")
            net_label.grid(column=1, row=row_count)
            net_speed = {"label": net_label, "method": lambda: f"{hardware['motherboard'].get_network_speed() / 1000000:.2f}", "unit": " MB/s", "colour": STD_TXT}
            label_list["Net_Speed"] = net_speed
            row_count += 1

        elif comp == "GPUs":
            for gpu in hardware["GPUs"]:
                ttk.Label(frm, text=gpu.get_name()).grid(column=0, row=row_count)
                gpu_temp_label = ttk.Label(frm, text="0°C")
                gpu_temp_label.grid(column=1, row=row_count)
                gpu_temp = {"label": gpu_temp_label, "method": gpu.get_temp, "unit": "°C", "colour": gpu.get_colour}
                label_list[f"GPU{gpu.get_index()}_Temp"] = gpu_temp
                row_count += 1

        elif comp == "SSDs":
            for ssd in hardware["SSDs"]:
                ttk.Label(frm, text=ssd.get_name()).grid(column=0, row=row_count)
                ssd_temp_label = ttk.Label(frm, text="0°C")
                ssd_temp_label.grid(column=1, row=row_count)
                ssd_temp = {"label": ssd_temp_label, "method": ssd.get_temp, "unit": "°C", "colour": ssd.get_colour}
                label_list[f"SSD{ssd.get_index}_Temp"] = ssd_temp
                row_count += 1

    return (label_list, row_count)

# Function to refresh the vitals in the GUI
def update_vitals(labels):
    for part in labels.values():
        colour = part["colour"]() if callable(part["colour"]) else part["colour"]
        part["label"].config(text=f"{part['method']()}{part['unit']}", foreground=colour)