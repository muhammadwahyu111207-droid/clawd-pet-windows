# Clawd Pet Indonesia

An interactive pixel desktop pet for Windows, inspired by Indonesian internet culture. Choose from 16 roles, watch them roam your desktop, and discover their unique animations and interactions.

![Clawd Pet Indonesia banner](./banner.jpg)

## Download and installation

### Windows installer (recommended)

**[Download Clawd-Setup.exe](https://github.com/muhammadwahyu111207-droid/clawd-pet-windows/releases/download/v1.1.0/Clawd-Setup.exe)** — v1.1.0

The standalone Windows installer bundles Clawd and its required runtime. No separate Python installation or ZIP extraction is needed.

1. Download `Clawd-Setup.exe` from the official release.
2. Open the installer and follow the setup wizard.
3. Launch Clawd Pet Indonesia from the installed application.

### Portable ZIP (alternative)

The portable `ClawdPetIndonesia-windows.zip` is not currently attached to v1.1.0. Check the [release assets](https://github.com/muhammadwahyu111207-droid/clawd-pet-windows/releases/tag/v1.1.0) for availability. The automatically generated source-code ZIP is not the portable Windows build.

Asset redistribution rights are still under review. See [ASSET_LICENSES.md](ASSET_LICENSES.md) and [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

The application is unsigned. A checksum verifies that a file matches an expected digest, not that the program is safe or authorized. Review the source, check the checksum against the official release record, and investigate any security warning before executing a downloaded binary. Do not disable antivirus protection.

## Features

- 16 role-based desktop pets with pixel-art costumes, expressions, and speech bubbles.
- Free 2D roaming, drag-and-drop, size and color customization, and multi-pet interactions.
- Group dance, podium speech, character-specific activities, and choreographed duels.
- Shared volume control and coordinated audio playback between pets.
- Windows installer and a Python 3.12 source launcher.

## Controls

| Input | Action |
|---|---|
| Left click | Trigger a pet's signature action |
| Drag & drop | Reposition or gently launch the pet |
| Right click | Role, palette, size, volume, spawn, and special-action menu |

## Characters

Presiden, Mayor Ucup, Paspampres, Tukang Bakso, Clawd Kekar, Kurir MBG, Barista, MC Acara, Anak ITB, ITB Arsi, ITB Hima, Proklamator, Reza, Ladesh, Jotaro, and DIO.

## Source development (existing local copy)

The application uses Python 3.12, Tkinter and the Windows standard-library audio APIs. With the local project and its required assets already present, launch `Jalankan-Clawd-Laptop.bat` or `pythonw clawd_pet.py`. This does not provide permission to acquire or redistribute third-party media.

## Licensing and third-party content

Clawd Pet Indonesia is an independent, non-commercial fan project. It is not affiliated with or endorsed by the creators, institutions, public figures or brands referenced by the application.

- Code licensing is a separate decision: [LICENSE_SCOPE.md](LICENSE_SCOPE.md). No open-source license has been granted through this documentation.
- Per-asset status and source evidence: [ASSET_LICENSES.md](ASSET_LICENSES.md).
- Machine-readable inventory and hashes: [ASSET_MANIFEST.json](ASSET_MANIFEST.json).
- Credits, rights-holder context, and third-party notices: [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
