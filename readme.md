# Acer ALG RGB Keyboard Screen Sync

A lightweight, real-time ambient lighting script for **Acer ALG** laptops (tested on the **Acer ALG AL15G-53**) that samples the dominant color on your display and syncs it directly to your single-zone RGB keyboard backlight.

It uses Windows Desktop Duplication (`dxcam`) for hardware-accelerated, cursor-flicker-free screen capture and communicates with the Clevo/Insyde ACPI hardware interface (`InsydeDCHU.dll`).

---

## Features
- **Real-Time Screen Sync:** Smoothly matches your keyboard backlight to games, movies, and desktop wallpapers.
- **Zero Cursor Flickering:** Uses DirectX Desktop Duplication (`dxcam`) instead of legacy GDI capture so your mouse cursor never blinks.
- **Vibrancy Boost & Smoothing:** Enhances color saturation so desktop backgrounds don't look washed out, while smoothing transitions to prevent harsh strobing.
- **Low Resource Overhead:** Downsamples frames and runs at ~20 FPS for negligible CPU/GPU impact during gaming.
- **One-Click & Silent Startup:** Includes a batch launcher and a background VBScript wrapper so it can run invisibly on Windows startup.

---

## Prerequisites
1. **Laptop Model:** Acer ALG series (e.g., `AL15G-53`) with an RGB backlit keyboard.
2. **Acer Control Center:** Acer's official **Control Center** or **LEDs Keyboard Setting** utility must be installed (this provides the required `InsydeDCHU.dll` driver).
3. **Python 3.10+ (Windows):** Installed from [python.org](https://www.python.org/downloads/) with **"Add python.exe to PATH"** checked.

---

## Project Structure
```text
KeyboardSync/
├── sync.py            # Main Python script for screen capture & keyboard LED control
├── Start_Sync.bat     # Installs dependencies and runs the script in a terminal window
├── Silent_Start.vbs   # Runs sync.py silently in the background without a console window
└── README.md          # Project documentation
```

---

## Installation & Usage

### 1. Clone or Download
Download this repository or place `sync.py`, `Start_Sync.bat`, and `Silent_Start.vbs` into a folder (for example, `C:\Users\<YourUsername>\Desktop\KeyboardSync`).

### 2. First-Time Run
Double-click **`Start_Sync.bat`**.
- On the first launch, it will automatically install `dxcam` and `numpy`.
- Once installed, your keyboard backlight will immediately begin syncing with your display.
- Close the command prompt window whenever you want to stop it.

### 3. Run Silently in the Background
Double-click **`Silent_Start.vbs`** to run the sync invisibly without keeping a command prompt window open on your taskbar.

### 4. Auto-Start with Windows (Optional)
1. Update the file path inside `Silent_Start.vbs` to match where you saved `sync.py`:
   ```vbscript
   Set WshShell = CreateObject("WScript.Shell")
   WshShell.Run "pyw ""C:\Path\To\Your\KeyboardSync\sync.py""", 0, False
   ```
2. Right-click **`Silent_Start.vbs`** and select **Create shortcut**.
3. Press `Win + R`, type `shell:startup`, and press **Enter**.
4. Move the newly created shortcut into the **Startup** folder.

---

## Stopping & Uninstalling
- **Stop Background Sync:** Open **Task Manager** (`Ctrl + Shift + Esc`), locate **Python** (`pyw.exe`) under *Background processes*, right-click it, and select **End task**.
- **Disable Auto-Start:** Open `shell:startup` via `Win + R` and delete the `Silent_Start.vbs` shortcut.
- **Complete Removal:** Delete the project folder and optionally run `py -m pip uninstall dxcam numpy -y` in Command Prompt.

---

## Notes & Limitations
- **DRM Content:** Copy-protected streaming services (such as Netflix or Prime Video in certain browsers) block screen capture at the OS level, which may cause the keyboard to stay dim during playback.
- **Acer Control Center:** Keep the manual color picker in Acer Control Center closed while syncing, otherwise both apps will compete to set the keyboard color.

---

## Disclaimer
This software interacts with the laptop's Embedded Controller via the vendor-supplied `InsydeDCHU.dll` interface. Use at your own discretion.