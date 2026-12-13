from tkinter import *
from tkinter import ttk
from cpu import CPU
from gpu import *
from hardware import *
from label import *
import psutil


def main():

    #create hardware list
    hardware = create_hardware_list()

    # Closing function to ensure proper shutdown of GPU monitoring
    def on_closing():
        for gpu in hardware["GPUs"]:
            gpu.__close__()
        root.destroy()

    # Function to refresh the vitals in the GUI
    def refreshVitals(labels):
        update_vitals(labels)
        root.after(1000, refreshVitals, labels)  # Refresh every 1 second

    # Create the main window
    root = Tk()
    root.title("System Vitals Monitor")
    frm = ttk.Frame(root, padding=10)
    frm.grid()

    # Create labels for CPU, RAM, Disk, Network, GPU and SSDs
    body = label_create(frm, hardware)
    labels, row_count = body
    ttk.Button(frm, text="Quit", command = on_closing).grid(column=1, row=row_count)

    # Initial call to start the refresh loop
    refreshVitals(labels)
    root.mainloop()

if __name__ == "__main__":
    main()