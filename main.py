from tkinter import *
from tkinter import ttk
from gpu import *
from hardware import *
from label import *
import psutil
from constants import *


def main():

    #create hardware list
    hardware = create_hardware_list()

    # Closing function to ensure proper shutdown of GPU monitoring
    def on_closing():
        for gpu in hardware["GPUs"]:
            gpu.__close__()
        root.destroy()

    # Minimize the window while keeping it available from the taskbar or dock
    def minimize_window():
        root.iconify()

    # Function to refresh the vitals in the GUI
    def refreshVitals(labels):
        update_vitals(labels)
        root.after(1000, refreshVitals, labels)  # Refresh every 1 second

    # Create the main window
    root = Tk()
    root.title("System Vitals Monitor")
    root.configure(background=BK_GRD)

    style = ttk.Style(root)
    style.theme_use("clam")
    style.configure("TFrame", background=BK_GRD)
    style.configure("TLabel", background=BK_GRD, foreground=FR_GRD)
    style.configure("App.TButton", foreground=FR_GRD, background=BK_GRD)
    style.map(
        "App.TButton",
        background=[("pressed", "#404040"), ("active", "#333333")],
    )
    frm = ttk.Frame(root, padding=10)
    frm.grid()

    # Create labels for CPU, RAM, Disk, Network, GPU and SSDs
    body = label_create(frm, hardware)
    labels, row_count = body
    ttk.Label(frm, text="Current").grid(column=1, row=0)
    ttk.Label(frm, text="Peak").grid(column=2, row=0)
    ttk.Label(frm, text="Average").grid(column=3, row=0)
    ttk.Button(frm, text="Quit", style="App.TButton", command = on_closing).grid(column=3, row=row_count)
    ttk.Button(frm, text="Hide", style="App.TButton", command=minimize_window).grid(column=2, row=row_count)

    # Initial call to start the refresh loop
    refreshVitals(labels)
    root.mainloop()

if __name__ == "__main__":
    main()