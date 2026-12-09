import ctypes
import os
import time
import dxcam
import numpy as np

def find_driver():
    search_folders = [
        r"C:\Program Files",
        r"C:\Program Files (x86)",
        r"C:\Windows\System32"
    ]
    for folder in search_folders:
        for root, _, files in os.walk(folder):
            if "InsydeDCHU.dll" in files:
                return os.path.join(root, "InsydeDCHU.dll")
    return None

dll_path = find_driver()
if not dll_path:
    exit()

dchu = ctypes.WinDLL(dll_path)
dchu.SetDCHU_Data.argtypes = [ctypes.c_int, ctypes.POINTER(ctypes.c_ubyte), ctypes.c_int]
dchu.SetDCHU_Data.restype = ctypes.c_int

def set_color(r, g, b):
    payload = (ctypes.c_ubyte * 4)(int(g), int(r), int(b), 0xF0)
    dchu.SetDCHU_Data(0x67, payload, 4)

def boost_vibrancy(r, g, b):
    avg = (r + g + b) / 3.0
    r = min(255, max(0, avg + (r - avg) * 1.4))
    g = min(255, max(0, avg + (g - avg) * 1.4))
    b = min(255, max(0, avg + (b - avg) * 1.4))
    return r, g, b

# output_color="BGRA" uses pure NumPy instead of requiring cv2
camera = dxcam.create(output_color="BGRA")
prev = np.array([0.0, 0.0, 0.0])

print("Syncing! Your keyboard is now matching your screen without cursor blinking.")

while True:
    frame = camera.grab()
    if frame is not None:
        img = frame[::16, ::16, :3]
        bgr = img.mean(axis=(0, 1))
        rgb = np.array([bgr[2], bgr[1], bgr[0]])
        prev = prev * 0.65 + rgb * 0.35
        r, g, b = boost_vibrancy(*prev)
        set_color(r, g, b)
    time.sleep(0.05)