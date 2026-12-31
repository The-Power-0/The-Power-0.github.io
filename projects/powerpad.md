---
layout: default
title: "PowerPad"
description: "Session-wide QR Controller integration and linked game profiles for Playnite."
project: "PowerPad"
permalink: /projects/powerpad/
---
{% raw %}
**Release checked:** [v0.1.1](https://github.com/The-Power-0/PowerPad/releases/tag/v0.1.1). Install the .pext through Playnite 10 and restart. A separately installed, licensed QR Controller is required. Enable the session only when you want phone controllers; local interoperability still needs validation.

Independent of Playnite, QR Controller and Aniki ReMake; does not distribute their software or assets.

## Quick links

- [Repository](https://github.com/The-Power-0/PowerPad)
- [All releases](https://github.com/The-Power-0/PowerPad/releases)
- [Report an issue](https://github.com/The-Power-0/PowerPad/issues)
- [Integration guides](/integrations/)

## Technical guide

Session-wide phone controller integration for Playnite and optional Aniki ReMake theme integration. Built for party games, local multiplayer and living-room PCs.

## Install

Download the .pext from [Releases](https://github.com/The-Power-0/PowerPad/releases), open it with Playnite 10, install and restart. For portable/manual installation, extract the ZIP into a new folder inside Playnite's Extensions directory (extension.yaml at the folder root). PowerPad requires Windows, Playnite 10, .NET Framework 4.8, and a separately installed licensed copy of QR Controller.

## Use

- Desktop: Extensions > PowerPad > Phone controllers, or right-click a game and choose PowerPad > Link QR Controller profile.
- Fullscreen: Ctrl+Shift+J while Playnite is focused, or use the registered `playnite://powerpad/` link. The URI opens the panel only; it never enables or disables a session.
- Turn on the session once. QR Controller will start (or an already running instance is adopted). Disable it explicitly when the session ends; PowerPad never kills the process. A QR Controller instance started independently is left running on disable.
- Leave the toggle off for physical-controller play. Game launches and exits no longer invoke any QR Controller lifecycle action.
- QR Controller is auto-detected from Steam libraries; manually browse to its executable if needed. Choose a profile and map it to a game by Playnite's stable GUID. Use the optional default profile to return to a navigation layout.
- PowerPad uses exact Windows accessibility names or AutomationIds, with an optional profile picker control. Inspect accessible controls while QR Controller is showing the correct screen, copy the unique name/ID into the picker/profile fields, and use Test profile now. If the current QR Controller version does not expose accessible profile actions, switch it manually. There is no assumed CLI or undocumented protocol.
- Use Open QR Controller to bring its native window forward. Open the join screen, return to Playnite via Alt+Tab, reopen PowerPad and choose Show & scan QR to temporarily foreground the window and decode its actual QR payload in memory. Try background import is also available; if capture is unavailable, paste its current join link. Settings & diagnostics provides a copyable report of process/window status and accessible controls. Do not reuse stale links. No join URL is saved on disk or sent to a server.

## Session rules

| Event | Disabled | Enabled |
|---|---|---|
| Playnite opens | No launch (default) | Restores only if remember mode opted in |
| Game starts | No QR Controller action | Request linked profile, if any |
| Game ends/cancels | No action | Optionally request default after final tracked game |
| Toggle off | No action | Gracefully close only the process PowerPad started |
| QR Controller exits unexpectedly | No action | User must explicitly enable again; no game event starts it |

Native selections are best effort. An accessible selection is checked when supported; an invocation alone is reported as unverified. Profile operations are bounded and fail open so games can still launch. PowerPad never changes virtual device counts automatically or promises a game supports more players than it actually does. QR Controller owns layouts and player assignments; connection persistence depends on its own behavior.

## Aniki ReMake

See [theme integration](https://github.com/The-Power-0/PowerPad/blob/main/docs/aniki.md). PowerPad exposes a standard Playnite theme element and does not fork or overwrite your existing Aniki installation. Adding a controller-focusable quick-access entry requires theme support or a local, version-specific theme customization.

## Development

Windows CI runs the pure session logic harness and builds against the public Playnite SDK. `dotnet run --project tests/PowerPad.Tests.csproj` and `dotnet build src/PowerPad.csproj -c Release`. The preview package is not a guarantee of successful end-to-end QR Controller / Aniki interoperability. Please test on your Windows PC before a party.

PowerPad is independent of Playnite, QR Controller and Aniki ReMake, and does not distribute their assets or software.
{% endraw %}
