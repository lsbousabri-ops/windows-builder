import tkinter as tk
import ctypes
import win32gui
import win32con

SWP_NOSIZE = 0x0001
SWP_NOZORDER = 0x0004
HWND_TOPMOST = -1

class FancyZones:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("SnapZones Pro")
        self.root.geometry("320x400")
        self.root.attributes('-topmost', True)
        self.root.configure(bg='#1e1e1e')
        self.zones = {
            "50-50": [(0,0,0.5,1), (0.5,0,1,1)],
            "70-30": [(0,0,0.7,1), (0.7,0,1,1)],
            "Three columns": [(0,0,0.33,1), (0.33,0,0.66,1), (0.66,0,1,1)],
            "Four quadrants": [(0,0,0.5,0.5), (0.5,0,1,0.5), (0,0.5,0.5,1), (0.5,0.5,1,1)]
        }
        self.setup_ui()
        self.root.mainloop()
    
    def setup_ui(self):
        tk.Label(self.root, text="SnapZones Pro", fg='white', bg='#1e1e1e', font=('Arial', 14, 'bold')).pack(pady=10)
        for zone_name in self.zones:
            btn = tk.Button(self.root, text=zone_name, command=lambda z=zone_name: self.apply_zone(z),
                           bg='#0078d4', fg='white', font=('Arial', 10))
            btn.pack(pady=5, padx=20, fill='x')
        info = tk.Label(self.root, text="Drag any window to the green area\nto snap automatically", fg='gray', bg='#1e1e1e')
        info.pack(pady=20)
    
    def apply_zone(self, zone_name):
        hwnd = win32gui.GetForegroundWindow()
        zones = self.zones[zone_name]
        x1, y1, x2, y2 = zones[0]
        user32 = ctypes.windll.user32
        sw = user32.GetSystemMetrics(0)
        sh = user32.GetSystemMetrics(1)
        nx = int(x1*sw)
        ny = int(y1*sh)
        nw = int((x2-x1)*sw)
        nh = int((y2-y1)*sh)
        win32gui.SetWindowPos(hwnd, HWND_TOPMOST, nx, ny, nw, nh, SWP_NOZORDER)
        print(f"Window snapped to {zone_name} zone!")

if __name__ == "__main__":
    FancyZones()
