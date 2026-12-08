from tkinter import *
from tkinter import ttk
from updateVitals import updateVitals
from hardware import gpu

def main():
    def refreshVitals():
        vitals = updateVitals()
        cpu_label.config(text=f"{vitals['CPU Usage']}%")
        ram_label.config(text=f"{vitals['RAM Usage']}%")
        disk_label.config(text=f"{vitals['Disk Usage']}%")
        net_label.config(text=f"{vitals['Network Speed']/1000000:.2f} MB/s")
        cputz_label.config(text=f"{vitals['CPU Thermal Zone']}°C")
        cpu_chip1_label.config(text=f"{vitals['CPU Chip 1 Temp']}°C")
        cpu_chip2_label.config(text=f"{vitals['CPU Chip 2 Temp']}°C")
        gpu_temp_label.config(text=f"{list(vitals[gpu.name])[0]}°C" if gpu.name in vitals else "N/A")
        root.after(1000, refreshVitals)  # Refresh every 1 second

    root = Tk()
    root.title("System Vitals Monitor")
    frm = ttk.Frame(root, padding=10)
    frm.grid()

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
    ttk.Label(frm, text="CPU Thermal Zone:").grid(column=0, row=4)
    cputz_label = ttk.Label(frm, text="0°C")
    cputz_label.grid(column=1, row=4)
    ttk.Label(frm, text="CPU Chip 1 Temp:").grid(column=0, row=5)
    cpu_chip1_label = ttk.Label(frm, text="0°C")
    cpu_chip1_label.grid(column=1, row=5)
    ttk.Label(frm, text="CPU Chip 2 Temp:").grid(column=0, row=6)
    cpu_chip2_label = ttk.Label(frm, text="0°C")
    cpu_chip2_label.grid(column=1, row=6)
    ttk.Label(frm, text="GPU Temp:").grid(column=0, row=7)
    gpu_temp_label = ttk.Label(frm, text="0°C")
    gpu_temp_label.grid(column=1, row=7)

    ttk.Button(frm, text="Quit", command = root.destroy).grid(column=1, row=8)

    refreshVitals()  # Initial call to start the refresh loop
    root.mainloop()



if __name__ == "__main__":
    main()