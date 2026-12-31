# Clawd Pet Indonesia

An interactive pixel desktop pet for Windows, inspired by Indonesian internet culture. Choose from 16 roles, watch them roam your desktop, and discover their unique animations and interactions.

![Clawd Pet Indonesia banner](./banner.jpg)

## Features

- 16 role-based desktop pets with pixel-art costumes, expressions, and speech bubbles.
- Free 2D roaming, drag-and-drop, size and color customization, and multi-pet interactions.
- Group dance, podium speech, character-specific activities, and choreographed duels.
- Shared volume control and coordinated audio playback between pets.
- Windows portable build and a Python 3.12 source launcher.

## Installation and release status

The existing v1.1.0 Windows release uses a PyInstaller onedir ZIP. See the [release record](https://github.com/muhammadwahyu111207-droid/clawd-pet-windows/releases/tag/v1.1.0) for its version and file listing. Asset redistribution rights are still under review; no new binary is being announced by this documentation update.

The application is unsigned. A checksum verifies that a file matches an expected digest, not that the program is safe or authorized. Review the source, check the checksum against the official release record, and investigate any security warning before executing a downloaded binary. Do not disable antivirus protection.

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

Some third-party audio, character references and other media have not obtained verified redistribution authorization. Attribution, non-commercial intent, fan-project status and this documentation do not grant permission or eliminate copyright risk. A source listed as unknown has not been independently identified. Do not interpret a public repository as a license to reuse every file.

If you have a source correction or rights-related concern, please use the repository's [Issues](https://github.com/muhammadwahyu111207-droid/clawd-pet-windows/issues) or GitHub's official reporting channels. No sensitive personal information is needed in a public issue.
