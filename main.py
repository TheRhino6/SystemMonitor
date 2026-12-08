from tkinter import *
from tkinter import ttk
from updateVitals import updateVitals

def main():
    def refreshVitals():
        vitals = updateVitals()
        cpu_label.config(text=f"{vitals['CPU Usage']}%")
        ram_label.config(text=f"{vitals['RAM Usage']}%")
        disk_label.config(text=f"{vitals['Disk Usage']}%")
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
    ttk.Button(frm, text="Quit", command = root.destroy).grid(column=1, row=3)

    refreshVitals()  # Initial call to start the refresh loop
    root.mainloop()



if __name__ == "__main__":
    main()