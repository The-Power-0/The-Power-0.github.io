---
layout: default
title: "8PM Mario Kart Wii"
description: "Portable WiiCompiled setup for the upstream eight-player splitscreen mod."
project: "8PM-Mario-Kart-Wii"
permalink: /projects/8pm-mario-kart-wii/
---
{% raw %}
**Release checked:** [v0.9.0-beta](https://github.com/The-Power-0/8PM-Mario-Kart-Wii/releases/tag/v0.9.0-beta). Extract the Windows setup ZIP, select your own supported disc image, and choose a writable folder. Full recompilation and eight-player gameplay require physical acceptance testing.

Based on [therenow9's MKWii 8P Splitscreen](https://github.com/therenow9/mkwii-8p-splitscreen), with [WiiCompiled](https://github.com/patchzyy/Wiicompiled) and optional Retro Rewind. No game files included.

## Quick links

- [Repository](https://github.com/The-Power-0/8PM-Mario-Kart-Wii)
- [All releases](https://github.com/The-Power-0/8PM-Mario-Kart-Wii/releases)
- [Report an issue](https://github.com/The-Power-0/8PM-Mario-Kart-Wii/issues)
- [Integration guides](/integrations/)

## Technical guide

Portable, Windows-native recompilation setup for the GPLv3 [MKWii 8P Splitscreen](https://github.com/therenow9/mkwii-8p-splitscreen) mod. Built for local sessions with up to eight players. **WiiCompiled only**; Dolphin and real Wii support remain in upstream development source, but are not shipped as player-facing targets.

## Portable Edition — v0.9.0-beta

- Standalone native launcher, no installed emulator.
- Separate original-game and optional offline Retro Rewind editions.
- Temporary short drive alias for compilation and runtime, without global MAX_PATH changes.
- Relative WiiCompiled asset paths; the game, pack, toolkit, source disc, NAND, settings and caches travel with the install.
- Staged setup updates, retained rollback folders, and no recompilation when the version and payload are unchanged.
- Existing SplitScreen8 gameplay from upstream v1.2.1, unchanged.

The original mod supports PAL, USA and Japanese disc images (RMCP01, RMCE01, RMCJ01); Korean (RMCK01) is unsupported. You must supply your own disc image. Optional Retro Rewind requires your own local 6.13.5 pack. No game data is distributed.

## Installation

Download the Windows setup archive from [v0.9.0-beta](https://github.com/The-Power-0/8PM-Mario-Kart-Wii/releases/tag/v0.9.0-beta). Extract the archive, run **8PM Mario Kart Wii Setup.exe**, select your disc and a new empty install folder. To update, select the same installation folder; the stored disc is reused. Keep its contents together.

    8PM Mario Kart Wii/
      8PM Mario Kart Wii.exe
      disc.iso (or original supported image format)
      mkw/
        portable.txt
        Install/       # Native executable, locally extracted DATA, toolkit
        UserData/      # Runtime saves, config, NAND, caches
        Pack/          # Local SplitScreen8 data
      rr/              # Optional separate Retro Rewind edition
      rr-source/       # Optional private, pristine RR input for future updates

For Playnite, target the launcher executable. Set arguments to **--edition mkw** (original) or **--edition rr** (Retro Rewind). Close the game and setup before moving the folder. Do not launch the internal WiiCompiled setup directly; the 8PM launcher manages the short path.

The port retains WiiCompiled's original runtime requirements and eight-player SDL controller support. QR Controller/PowerPad mappings are not included yet and need an eight-controller play test. Network paths and paths too long for Windows' SUBST command itself are not supported.

## Development

The shipped setup entry point is tools/portable_setup.py, with a separate portable_launch.py. The Windows package workflow verifies the exact upstream 1.2.1 archive SHA256 before reusing the unchanged mod-only binary payload; then freezes the new setup and launcher with Python 3.12 and PyInstaller. It never needs a game disc in CI. See tools/package_portable.py and tools/release_docs/8PM-README.txt.

Automated tests exercise folder relocation, path checks, Windows temporary-drive allocation and nested save preservation. Full native recompilation and eight-player gameplay require a user-supplied disc and remain acceptance tests before a stable release.

For upstream game code, build dependencies, and architecture, see the [original README at the pinned v1.2.1 commit](https://github.com/therenow9/mkwii-8p-splitscreen/blob/28a4e60a95c4f3206dc0cd691423552298efdf15/README.md).

## Credits and license

Original SplitScreen8 author: [therenow9](https://github.com/therenow9). Credit to [WiiCompiled](https://github.com/patchzyy/Wiicompiled), [Retro Rewind](https://github.com/Retro-Rewind-Team/rr-pulsar), Pulsar, and their contributors. The fork's new setup/launcher is GPLv3. See LICENSE and the packaged SOURCE.txt and LICENSES notices. Original game resources are generated from the player's files only and may not be redistributed.
{% endraw %}
