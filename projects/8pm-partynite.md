---
layout: default
title: "8PM PartyNite Extension"
description: "Background QR Controller party sessions, game-specific layouts and controller controls for Playnite."
project: "8PM-PartyNite"
permalink: /projects/8pm-partynite/
---
{% raw %}
**Release:** [v0.2.1](https://github.com/The-Power-0/8PM-PartyNite/releases/tag/v0.2.1), formerly PowerPad. The Windows build and automated session tests validate the package; actual QR Controller and Aniki UI integration require local testing.

## Quick links

- [Repository](https://github.com/The-Power-0/8PM-PartyNite)
- [All releases](https://github.com/The-Power-0/8PM-PartyNite/releases)
- [Report an issue](https://github.com/The-Power-0/8PM-PartyNite/issues)
- [Integration guides](/integrations/)

## Install or upgrade

Download the .pext from Releases, open with Playnite 10, install and restart. Existing PowerPad users can upgrade in place: the extension GUID, internal module and settings are retained. For a manual/portable installation, extract the ZIP into the extension directory with extension.yaml at its root. A separately installed, licensed QR Controller and Windows with .NET Framework 4.8 are required.

## Start a party session

- In Playnite choose **Extensions → 8PM PartyNite → Toggle phone controller session** to start or stop without showing the management panel. **Phone controllers** opens the panel. In Fullscreen, Ctrl+Shift+J or `playnite://powerpad/` opens the panel only.
- Leave the session disabled for physical-controller play. When enabled, QR Controller is started or its existing verified process is adopted. Games do not restart or stop it. Only the process originally started by PartyNite is asked to close when the session is disabled.
- **Start QR Controller minimized** is the default startup preference; it requests a nonactivating minimize after startup. A brief startup flash may occur. A native tray mode is not assumed.
- QR Controller is auto-detected in Steam libraries; if necessary choose its executable in Settings. Process matching uses the verified image path and works across the 32-bit/64-bit boundary.

## Room mode and controller count

Choose **Keep current**, **Open Room** or **Room Security** for the next native startup. Open Room permits devices with the join link to join without individual approval; only choose it on a trusted network. PartyNite applies the startup preference to the recognized saved setting while QR Controller is stopped and attempts to reapply it using the native switch once the controller window is initialized. While a session is running, use **Secure lobby** (checked = secure, unchecked = Open Room) to request a live change without restarting QR Controller. PartyNite checks the saved state before reporting success. If the native switch cannot be identified uniquely or the change cannot be confirmed, it reports that limitation instead of clicking blindly. Import the join QR again after a room change.

Use +/- Controller to request an increase or decrease using the application's native controls (1–32 slots). The requested native count is checked before reporting success. Controller adjustment is disabled while a tracked game is active. Refresh status reads the saved count, which can lag briefly. The real game may support fewer controllers; test the selected emulation/controller mode separately.

## Game profiles

Filter by Playnite category or search for a game. Custom controllers are discovered from:

```text
%APPDATA%\QRController\Data\CustomControllers\Custom_Controller
```

Each folder containing controller.html is eligible; incomplete folders are ignored. Choose a layout from the dropdown or supply its native accessible label/ID manually. **Save game link** associates it with the stable Playnite game GUID. **Test profile now** attempts selection with the session running; **Remove link** clears the association and optional count override.

Optional per-game controller counts are applied before the first tracked game starts; **Keep current count** is safer for mid-party continuity. Profile selection uses the detected controller picker and exact list-item labels. A unique manual picker override remains available. If the app has not exposed an accessible action or assignment cannot be confirmed, PartyNite reports the limitation and does not assume success. Configure an optional default layout after the final tracked game ends.

## Show a join QR code

Select **Import QR code** to capture the actual join code in the background without switching away from Playnite. If import fails, ensure QR Controller is running on its join screen and retry. Join URLs are processed in memory and never stored or logged. Do not reuse an old session link.

## Session rules

| Event | Disabled | Enabled |
|---|---|---|
| Playnite opens | No launch (default) | Restores only if remember mode opted in |
| First tracked game starts | No controller action | Request optional count and linked profile |
| Additional game starts | No controller action | Request linked profile; no count change |
| Last tracked game stops/cancels | No controller action | Optionally request default layout |
| Toggle off | No action | Gracefully close only the session-owned process |
| QR Controller exits unexpectedly | No action | Explicit re-enable required |

Native operations are bounded and best effort; game startup continues even if a profile/count cannot be applied. The extension does not provide additional game player support, or guarantee connection persistence across device changes.

## Aniki ReMake

See [theme integration](https://github.com/The-Power-0/8PM-PartyNite/blob/main/docs/aniki.md). The legacy PowerPad custom element and URI identifiers remain compatible. No automatic theme patch is applied.

## Development and troubleshooting

Windows CI runs the pure session and layout discovery tests and builds against the public Playnite SDK. Run `dotnet run --project tests/PowerPad.Tests.csproj -c Release` and `dotnet build src/PowerPad.csproj -c Release`. Settings & diagnostics provides process/window and accessibility information. If native actions fail, ensure QR Controller displays its main screen and check the native app directly and export the diagnostics if needed. Test actual inputs before a party.

Independent of Playnite, QR Controller and Aniki ReMake; no third-party software or assets are distributed.
{% endraw %}
