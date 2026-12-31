---
layout: default
title: "8PM Mario Party 7"
description: "Portable Windows launcher and eight-controller bridge for the game's native eight-player modes."
project: "8PM-Mario-Party-7"
permalink: /projects/8pm-mario-party-7/
---
{% raw %}
**Release checked:** [v0.1.0-alpha.5](https://github.com/The-Power-0/8PM-Mario-Party-7/releases/tag/v0.1.0-alpha.5). Download the Windows ZIP and use setup with your own supported Mario Party 7 disc dump. Connect eight separate gamepads and choose a native eight-player mode; ordinary four-player minigames remain four-player with teammate handoff.

Built on [mp7-recomp](https://github.com/Vyzroh/mp7-recomp); no game data or proprietary assets included. Unofficial fan project.

## Quick links

- [Repository](https://github.com/The-Power-0/8PM-Mario-Party-7)
- [All releases](https://github.com/The-Power-0/8PM-Mario-Party-7/releases)
- [Report an issue](https://github.com/The-Power-0/8PM-Mario-Party-7/issues)
- [Integration guides](/integrations/)

## Technical guide

An experimental portable Windows recompilation frontend and local eight-controller bridge for Mario Party 7, built on [mp7-recomp](https://github.com/Vyzroh/mp7-recomp). **No game data is included.** You supply your own supported game dump; setup recompiles it locally. This is not a standalone recreation of the game.

## Getting started

1. Download and extract the Windows x64 ZIP from [Releases](https://github.com/The-Power-0/8PM-Mario-Party-7/releases).
2. Open **8PM-Mario-Party-7.exe**, select your own supported disc image (USA Rev 1, Europe Rev 0, or Japan Rev 0; check the upstream compatibility notes), and choose a writable installation folder. Click Setup. The compiler and dependencies are included.
3. Install the bundled QR layout as described below. Connect eight distinct virtual gamepads and press Play.
4. The party lobby shows four color-coded teams with eight individual seats and live input activity. Players press A to claim and confirm their seat. Click a seat first to place a particular player there; pressing an assigned player's A swaps that player with the selected occupant. The swapped occupant must reconfirm. F2 fills available seats in controller order; F3 shuffles teams. A confirms/removes readiness. READY ALL (F4) is a host override for testing.
5. Click **Start Party** or press Start/Enter once all eight are ready. In the game select a native eight-player mode; each team represents one GameCube controller port. For four full independent controllers, use **Standard 4P** instead.

## QR Controller

The [8PM Mario Party 7 layout](https://github.com/The-Power-0/8PM-Mario-Party-7/blob/main/controllers/80070001-Custom_Controller-8PM%20Mario%20Party%207.html) is included in the release's `controllers/` folder. In QR Controller, open Select Controller Type → Open save folder, copy the HTML file there, refresh/restart QR Controller and select the 8PM profile. Connect eight phones as distinct virtual gamepads (PlayStation mapping); the same layout is used for all eight. Keep the recomp's default SDL gamepad bindings.

| Phone control | Eight-player mode | Standard minigame |
|---|---|---|
| Large movement stick | Your own main or C-stick | Main stick |
| ACTION / L | Your own L or R action | L |
| R | Your own L or R action | R |
| Center stick | Reserved for full-pad control | C-stick |
| A/B/X/Y, Z, D-pad, Start | Shared per team | Original full-pad controls |
| HANDOFF | Take full control of your team | Pass full control to your seat |

Automatic routing reads the active regional game overlay, waits for a stable observation, and switches mode without changing the game clock. Native eight-player minigames use split input; known ordinary minigames use a single full pad per team (selected teammate when the guest roster matches the original board pairs; otherwise left by default, or right when left is missing). Known front-end menus accept movement from either partner. Board, instruction, and unknown overlays conservatively retain split. Back/Select (HANDOFF) manually grants your seat full control until the next stable scene; press again to restore automatic routing. F9 temporarily forces split; Shift+F9 restores automatic routing immediately.

Disconnected seats go neutral without moving other players. If one seat is vacant, A on a new controller reclaims it. For multiple vacant seats, F2 cycles the target (shown in the window title and log); press A on the intended replacement. Windowed mode makes the recovery status visible.

## Portable installation

### Updating an existing installation

Close the game, extract the new release to a temporary folder, and run its setup executable. Select the **existing** installation folder, leave the disc image blank, and click **Update / Repair**. The setup compares files, skips unchanged program files, preserves the local `user/` folder, and reuses compatible compiled modules and shader caches. If a future compiler, patch or ABI change requires rebuilding, setup will rebuild only the affected code. An interrupted setup can be repaired if the extracted disc is intact. Keep a backup of the installation before updating.

Virtual and physical gamepad input is enabled while the game window is unfocused by default; keyboard input still requires focus. To opt out, set `SDL_JOYSTICK_ALLOW_BACKGROUND_EVENTS=0` before launching. In standard minigames the title shows **GUEST SELECTION** when the detected participant roster matches the stored board pairs; **DEFAULT / HANDOFF** means the game-aware mapping could not be established. HANDOFF remains available to each teammate. This is experimental: verify actual participant selection in a live board game.

Keep the entire folder together. The setup program, native host, runtime libraries, compiler, and local `user/` directory are relative to that folder. Locally generated game files, compiled modules, settings and saves stay in `user/`. Copy or move the complete directory after closing the game; do not distribute the compiled game folder. A desktop shortcut, if opted into, needs recreating after moving. For Playnite, use the copied **8PM-Mario-Party-7.exe** with argument `--play` to go directly to the team lobby and launch fullscreen.

## 4K / 120 Hz and HD texture packs

In the game's startup settings, choose **Display → Internal Resolution → 6x (3840x2160)** and **Fullscreen Output → 4K / 120 Hz**, then start in Fullscreen. This requests an exclusive 3840×2160 mode at 120 or 119.88 Hz when the connected display/GPU supports it. Otherwise the runtime uses the current desktop mode and logs the fallback. You can also set Windows to 3840×2160 at 120 Hz and choose Desktop (current refresh). F11 toggles fullscreen.

The display refresh does not double the game's simulation or animation rate: NTSC gameplay remains at native ~59.94 Hz (PAL 50 Hz), and suitable hardware can output that on a 120 Hz display. A true 120 FPS rendering/interpolation mod is not implemented.

For HD textures, download the Mario Party 7 portion of the [Mario Party 4–7 HD AI texture pack by Venomalia](https://forums.dolphin-emu.org/Thread-mario-party-4-7-hd-ai-24-11-2022) separately. It is not bundled or downloaded by this project.

1. Run setup once. Open **Quality → Open Texture Folder**, or navigate to the installation's `user/Load/Textures/GP7/`.
2. Extract the pack's **GP7 folder contents** into that folder, retaining the original file names and nested directories. Avoid creating a second GP7 folder inside it. Dolphin-format `tex1_*.png` and `tex1_*.dds` are recognized. A region-specific folder such as `GP7E01` beside GP7 takes priority for that region.
3. Turn on **HD Texture Pack** in Quality. Prefetch is optional: it trades additional RAM and startup time for fewer first-use loads.
4. Save settings and start the game. The renderer logs the game ID, texture folder and enabled preferences. When enabled, it searches for matching texture hashes and falls back to the original game textures when no replacement exists.

All settings and user-installed packs stay inside the portable installation. For advanced startup overrides: `--display-output 4k120 --hd-textures`; add `--prefetch-hd-textures` if desired. These options target the native host. Actual pack/gameplay and a physical 4K120 display still need end-to-end validation.

## Alpha scope

- Eight distinct physical/virtual SDL controllers with arbitrary host-side pairings and swap logic.
- Independent main/C-stick and L/R action inputs in native eight-player minigames.
- Shared A/B/X/Y/Z/Start/D-pad within each pair, as in the original four-port controller interface.
- Explicit readiness, team shuffle and single/multiple vacant-seat recovery without reordering surviving players.
- No new eight-player conversions of standard four-player minigames; those are backlogged.
- 8PM mode is local-only; mic and network multiplayer are not supported in this mode.
- Full original-game behavior, QR Controller interoperability, and portability after actual local recompilation need real-disc validation. This is a pre-release, not a claim of all-minigame compatibility.

Read [architecture and QA](https://github.com/The-Power-0/8PM-Mario-Party-7/blob/main/docs/8PM-ARCHITECTURE.md) for implementation details, [upstream documentation](https://github.com/The-Power-0/8PM-Mario-Party-7/blob/main/docs/UPSTREAM.md) for supported versions, and [the upstream project](https://github.com/Vyzroh/mp7-recomp) for original runtime history.

## License and credits

GPL-3.0, as inherited from Vyzroh/mp7-recomp. Retains upstream and third-party notices; see LICENSE and bundled notices. Research reference: [Mario Party 7 decompilation](https://github.com/mariopartyrd/marioparty7). The 8PM changes are host-side original controller and portability infrastructure, not distributed decompiled game assets or game binaries. Mario Party is the property of its respective owners. This project is unofficial.


## Automated validation (alpha.5)

Run `8PM-Validate.bat` from an already compiled portable installation, or in PowerShell:

```powershell
.\8PM-Validate.ps1 -Quick
.\8PM-Validate.ps1
```

The default suite covers the main menu, one board, five ordinary minigames and all twelve native eight-player minigames. Use `-Targets m707dll,m777dll` for a smaller custom suite. If your local PowerShell policy blocks scripts, launch with `powershell -NoProfile -ExecutionPolicy Bypass -File .\8PM-Validate.ps1 -Quick` (process-local only). No phones or QR Controller are needed. Leave the test windows alone.

The diagnostic host claims eight SDL virtual devices in the actual lobby, validates routing, synthetic roster handoff, manual ownership and disconnect/reclaim, then boots the real locally compiled game with an isolated profile. It tries START (and A fallback) in the instruction overlay. PASS requires an actual observed target overlay lasting at least 300 guest fields, guest PADRead samples for every seat against all four ports, and a clean host exit. Standard minigames expect only the active partner to control a full pad. The Null renderer avoids requiring graphics performance. Each case has a wall-clock deadline. The ZIP in `8PM-Validation-Reports` includes per-case logs and JSON summaries only; test profiles are separate. A failure is never silently treated as a pass.

This is a direct-start regression harness, not proof of full gameplay, visual correctness, phone transport, network latency, or a natural board-to-minigame handoff. SDL virtual foreground/background results are distinct from real QR device tests. Run setup to finish compiling overlay packs before validation.
{% endraw %}
