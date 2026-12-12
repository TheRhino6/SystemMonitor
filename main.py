from tkinter import *
from tkinter import ttk
from cpu import CPU
from gpu import GPU
from hardware import Motherboard
from hardware import *


def main():
    #create objects for CPU, GPU and Motherboard
    cpu = CPU()
    gpu = GPU()
    motherboard = Motherboard()

    # Closing function to ensure proper shutdown of GPU monitoring
    def on_closing():
        gpu.__close__()
        root.destroy()

    # Function to refresh the vitals in the GUI
    def refreshVitals():
        cpu_label.config(text=f"{cpu.get_usage()}%")
        ram_label.config(text=f"{motherboard.get_ram_usage()}%")
        disk_label.config(text=f"{motherboard.get_disk_usage()}%")
        net_label.config(text=f"{motherboard.get_network_speed()/1000000:.2f} MB/s")
        cputz_label.config(text=f"{cpu.get_temp()}°C", foreground=cpu.get_colour())
        gpu_temp_label.config(text=f"{gpu.get_temp()}°C", foreground=gpu.get_colour())


        root.after(1000, refreshVitals)  # Refresh every 1 second

    # Create the main window
    root = Tk()
    root.title("System Vitals Monitor")
    frm = ttk.Frame(root, padding=10)
    frm.grid()

    # Create labels for CPU, RAM, Disk, Network, and GPU
    ttk.Label(frm, text="CPU Usage:").grid(column=0, row=0)
    cpu_label = ttk.Label(frm, text="0%")
    cpu_label.grid(column=1, row=0)
    ttk.Label(frm, text="RAM Usage:").grid(column=0, row=1)
    ram_label = ttk.Label(frm, text="0%")
    ram_label.grid(column=1, row=1)
    ttk.Label(frm, text="Disk Usage:").grid(column=0, row=2)
    disk_label = ttk.Label(frm, text="0%")
    disk_label.grid(column=1, row=2)
    ttk.Label(frm, text="Network Speed:").grid(column=0, row=3)
    net_label = ttk.Label(frm, text="0 bytes/s")
    net_label.grid(column=1, row=3)
    ttk.Label(frm, text="CPU:").grid(column=0, row=4)
    cputz_label = ttk.Label(frm, text="0°C")
    cputz_label.grid(column=1, row=4)
    ttk.Label(frm, text="GPU Temp:").grid(column=0, row=7)
    gpu_temp_label = ttk.Label(frm, text="0°C")
    gpu_temp_label.grid(column=1, row=7)

    ttk.Button(frm, text="Quit", command = on_closing).grid(column=1, row=8)

    refreshVitals()  # Initial call to start the refresh loop
    root.mainloop()

if __name__ == "__main__":
    main()