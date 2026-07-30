# 🍷 SysCleaner — System Cleaner & Optimizer TUI for Windows

[![License: MIT](https://img.shields.io/badge/License-MIT-955251.svg)](LICENSE)
[![Python 3.13+](https://img.shields.io/badge/Python-3.13+-D4A574.svg)](https://www.python.org/)
[![Platform](https://img.shields.io/badge/Platform-Windows-7B9EB8.svg)](https://microsoft.com/windows)
[![Theme](https://img.shields.io/badge/Theme-Marsala%20%23955251-955251.svg)]()
[![Release](https://img.shields.io/github/v/release/yan-fab/syscleaner?color=7D9D6F)](https://github.com/yan-fab/syscleaner/releases)

> **SysCleaner** is a powerful, interactive Terminal User Interface (TUI) application designed to scan, analyze, and free up disk space on Windows systems. Designed with an elegant **Marsala Color Palette** (`#955251`), keyboard-navigable menus, rich tables, and standalone `.exe` distribution.

---

```
   _____            ________                          
  / ___/__  _______/ ____/ /__  ____ _____  ___  _____
  \__ \/ / / / ___/ /   / / _ \/ __ `/ __ \/ _ \/ ___/
 ___/ / /_/ (__  ) /___/ /  __/ /_/ / / / /  __/ /    
/____/\__, /____/\____/_/\___/\__,_/_/ /_/\___/_/     
     /____/                                           

[ADM] System Scanner & Cleaner -- Windows
------------------------------------------------------------
```

---

## ✨ Key Features

- 🖥️ **System Dashboard**: Complete SSD overview including drive model, total capacity, used and free space with a visual disk usage progress bar, plus folder size distribution across system directories.
- 📦 **Installed Applications Scanner**: Lists all Control Panel software sorted by size. Supports silent MSI uninstallation with interactive safety confirmation prompts.
- 📁 **Large Files Scanner**: Scans for the largest files across your system (default > 50 MB), displaying top 50 rankings, extension breakdown, and selective file deletion.
- 🧹 **Temp & Cache Cleaner**: Intelligent cleanup of system caches (`%TEMP%`, `Windows\Temp`, `Prefetch`), web browsers (Chrome, Edge), desktop apps (Spotify, Discord, Roblox, Steam), and package managers (`pip`, `npm`, `nuget`).
- 🔍 **Registry Scanner (Orphan Keys)**: Identifies and removes uninstalled program registry leftover keys safely.
- ❤️ **Disk Health Monitor**: Real-time SMART status monitoring for SSD/HDD, volume health integrity, and recent disk error log inspection.

---

## 🎨 Marsala Color Palette

The interface features a harmonious, high-contrast visual design centered around the **Marsala** color scheme:

| Color | Hex Code | Usage |
|---|---|---|
| **Marsala Core** | `#955251` | Headers, panel borders, and primary progress bars |
| **Light Marsala** | `#B87373` | Table borders and section separators |
| **Dark Marsala** | `#6B3A3A` | Subtitles and highlighted backgrounds |
| **Gold** | `#D4A574` | Table headers and active menu selections |
| **Cream / Warm White** | `#F5E6D3` | Labels, values, and primary body text |

---

## 🛠️ Built With

- **[Questionary](https://github.com/tmbo/questionary)** — Arrow-key (`↑` `↓`) interactive menus, multi-select checkboxes, and confirmation prompts.
- **[Rich](https://github.com/Textualize/rich)** — Rich text formatting, styled data tables, progress bars, and callout panels.
- **[PyFiglet](https://github.com/pwaller/pyfiglet)** — ASCII art header banners.
- **[Colorama](https://github.com/tartley/colorama)** — Cross-platform ANSI color rendering in Windows terminal.
- **[PyInstaller](https://pyinstaller.org/)** — Standalone `.exe` compilation (no Python environment needed).

---

## 🚀 Usage Instructions

### Option 1: Standalone Executable (`.exe`)
Download the latest pre-compiled binary from **[Releases](https://github.com/yan-fab/syscleaner/releases)**. Simply double-click `SysCleaner.exe` to run. No installation or Python setup required.

### Option 2: Running from Source Code

1. Clone the repository:
   ```bash
   git clone https://github.com/yan-fab/syscleaner.git
   cd syscleaner
   ```

2. Install requirements:
   ```bash
   pip install -r requirements.txt
   ```

3. Launch the TUI:
   ```bash
   python app.py
   ```
   *Or double-click `run.bat`.*

---

## 🏗️ Building the Executable

To compile a new standalone executable using PyInstaller:

```bash
build.bat
```
The output binary will be created in `dist/SysCleaner.exe`.

---

## 📝 License

Distributed under the [MIT License](LICENSE).
