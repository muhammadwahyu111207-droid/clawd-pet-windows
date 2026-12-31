![Clawd Pet Indonesia Banner](./banner.jpg)

# Clawd Pet Indonesia (Windows Desktop)

An interactive pixel desktop pet app for Windows featuring **16 unique characters**, retro pixel speech bubbles, free 2D roaming, and synced real meme/anime sound effects.

## Quick Download (No Python Required)
1. Open the [**Releases**](https://github.com/muhammadwahyu111207-droid/clawd-pet-windows/releases/latest) page.
2. Download **`ClawdPetIndonesia-windows.zip`** (and optional `SHA256SUMS.txt` to verify).
3. Right-click the ZIP → **Extract All**.
4. Open the extracted folder and double-click **`ClawdPetIndonesia.exe`**.

> **Antivirus / SmartScreen note:** Starting in **v1.1.0**, releases use PyInstaller `--onedir --noupx` inside a `.zip` instead of `--onefile` to greatly reduce Windows Defender false positives (such as `Trojan:Win32/Cloxer`). Because the app is unsigned, Windows SmartScreen may still show *"Windows protected your PC"* — click **More info → Run anyway**, or run directly from source with Python 3.12 below.

## What's New in v1.1.0
- Switched build from `--onefile` to `--onedir --noupx` (`.zip`) + added `SHA256SUMS.txt` verification.
- Updated 3 JoJo/DIO audio clips (`dio_clash.wav`, `dio_zawarudo.wav`, `fx_roller_muda.wav`) and synced fight choreography (~50.8s).
- `Jalankan-Clawd-Laptop.bat` now uses relative paths (`%~dp0`).

## Unique Characters (16 Roles)
- **Presiden** — full ~26.7s speech with podium, Merah-Putih flag, and synced subtitles.
- **Mayor Ucup** & **Paspampres** — always escorting and flanking Presiden on the left and right.
- **Anak ITB**, **ITB Arsi**, & **ITB Hima** — campus trio in dark-teal almet jackets that huddle together and dance in sync for **20 seconds** whenever any of them is clicked.
- **Reza** & **Ladesh** — inseparable duo with click-only gallon throw and 5K donation roast actions.
- **Jotaro** & **DIO** — bundled with Star Platinum & The World, featuring Time Stop, frozen silver knives, Road Roller dive slam, 2-meter Stand battle spacing, and a ~50.8s choreographed fight with zero overlapping audio.
- **Tukang Bakso**, **Clawd Kekar**, **Kurir MBG**, **Barista**, **MC Acara**, and **Proklamator**.

## Key Features
- Free 2D roaming across the entire desktop with soft edge bounce and personal space between characters.
- Retro stepped-corner pixel speech bubbles and proportional 5x5 bitmap font.
- Shared **Volume Suara (Semua)** global volume control from the right-click menu.
- Cross-window audio turn lock so voice lines and sound effects never overlap.
- Zero duplicate active roles and zero external dependencies (pure Python 3.12 standard library).

## Controls Overview
- **Left-click** — triggers the character's signature action (dance, gallon throw, Time Stop, etc.).
- **Drag & drop** — repositions or lightly launches a character.
- **Right-click** — opens the role menu, volume presets (`0%–100%`), size options, and special triggers (**Mulai Pidato!** on Presiden, **Mulai Tarung!** on Jotaro/DIO).

## Run from Source (Optional)
1. Install **Python 3.12** on Windows.
2. Double-click `Jalankan-Clawd-Laptop.bat` (or run `pythonw clawd_pet.py`).
