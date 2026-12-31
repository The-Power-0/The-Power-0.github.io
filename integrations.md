---
layout: default
title: Integrations & workflows
description: Choose the products that fit your devices and workflows.
permalink: /integrations/
---

## Entertainment: playback that follows you

**PowerPlay** and **PowerLink** work together, but PowerPlay also works without Home Assistant. Install PowerPlay on each Fire TV, then install PowerLink, register each TV and pair the app. Configure device wake routines and resolution policy for verified room-to-room handoffs. PowerShuffle history is managed in Home Assistant. Automatic A/V calibration uses PowerPlay 2.4.0 and PowerLink 1.2.0 or newer; the 1.2.2 release improves high-frame-rate recording analysis. Verify the recommended preview before saving.

<div class="callout"><strong>Learn more:</strong> <a href="/projects/powerplay/">PowerPlay</a> · <a href="/projects/powerlink/">PowerLink</a></div>

## TV home: one wallpaper library

**PowerBackdrop** manages media, schedules, optimized renditions and per-TV settings in Home Assistant. **PowerBackdrop Plugin** fetches the assigned verified image/video on demand; **PowerLauncher** plays the cached local media. Recommended documented combination: PowerBackdrop 0.6.4 Beta, Plugin 0.6.2 Beta, Launcher 0.9.13 Beta. The launcher releases the wallpaper player when covered and retains the poster. Set up the integration first, configure each plugin with its own device token, then choose the wallpaper provider in the launcher. Physical Fire TV performance remains under validation.

<div class="callout"><strong>Learn more:</strong> <a href="/projects/powerbackdrop/">PowerBackdrop</a> · <a href="/projects/powerbackdrop-plugin/">TV plugin</a> · <a href="/projects/powerlauncher/">PowerLauncher</a></div>

## Smart dashboards and audio

**HomeVision** displays your own web dashboard in fullscreen kiosk mode; it does not bundle a dashboard or its authentication. **PowerCast** receives compatible AirPlay audio, displays sender-provided artwork and optionally animates edge zones suitable for an external HDMI lighting setup. Launch either TV app through existing authorized Home Assistant Android TV controls if desired. Home Assistant is optional; no dedicated PowerCast integration is required.

<div class="callout"><strong>Learn more:</strong> <a href="/projects/homevision/">HomeVision</a> · <a href="/projects/powercast/">PowerCast</a></div>

## Gaming room: independent utilities

- **PowerMix** mixes game and voice audio on Windows, with direct LAN voice between peers. Use a trusted private network and select the correct playback and recording endpoints. No separate voice server is required.
- **PowerForge** is an experimental Acer Nitro cooling utility, independent of PowerMix. The published native-engine alpha is not cleared for new redistribution and hardware validation is pending.
- **PowerArena** uses a dedicated CS2 Game State Integration configuration to drive a standalone Fire TV ambient match display. It does not read game memory, manipulate inputs or require Home Assistant. Keep the receiver on a trusted LAN and the other GSI configurations untouched.

<div class="callout"><strong>Learn more:</strong> <a href="/projects/powermix/">PowerMix</a> · <a href="/projects/powerforge/">PowerForge</a> · <a href="/projects/powerarena/">PowerArena</a></div>

## 8PM: local multiplayer and phone controllers

**8PM PartyNite Extension** (formerly PowerPad) integrates an independently installed QR Controller with Playnite at session level, with minimized startup, per-game layout associations, native controller slot controls and a live Secure Lobby/Open Room toggle, an optional room startup preference and background-only QR import. It does not give a game additional player support. Choose a game that actually supports the planned controller count, and verify all distinct virtual controllers before your event. **8PM Party Golf** and **8PM SMBR2** share a Ryubing Joy-Con Left mapping; Mario Party 7 uses its own Windows bridge and bundled QR layout. Mario Kart Wii uses the portable WiiCompiled setup. Mario Strikers 0.9.2 is a full game-free Windows installer beta; own-game compilation and controller acceptance remain unverified. No original game data is distributed by these projects.

<div class="callout"><strong>Learn more:</strong> <a href="/projects/8pm-partynite/">8PM PartyNite</a> · <a href="/projects/8pm-mario-party-7/">Mario Party 7</a> · <a href="/projects/8pm-mario-kart-wii/">Mario Kart Wii</a> · <a href="/projects/8pm-mario-strikers/">Mario Strikers</a> · <a href="/projects/8pm-smbr2/">SMBR2</a> · <a href="/projects/8pm-party-golf/">Party Golf</a></div>

## Security, files and compatibility

Use authorized local connections and keep device tokens, credentials, signing material and game data private. Each project's version-specific setup, known limits and license prevail over this overview. Alpha and beta releases are not guarantees of real-world performance or compatibility. Read the [family licensing policy](https://github.com/The-Power-0/The-Power-0/blob/main/LICENSING.md) and the individual project notices.
