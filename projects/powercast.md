---
layout: default
title: "PowerCast"
description: "Native AirPlay audio receiver with album artwork, real-time visualizers and responsive Party Engine lighting."
project: "PowerCast"
permalink: /projects/powercast/
---
{% raw %}
**Release checked:** [v0.14.1](https://github.com/The-Power-0/PowerCast/releases/tag/v0.14.1). Install the signed APK, open PowerCast and choose your room in the sender's AirPlay picker. Physical display cadence and external HDMI lighting timing remain device-dependent.

Independent GPL-3.0-licensed fork of [FirePlay](https://github.com/jimnoneill/FirePlay); not affiliated with Apple or Amazon.

## Quick links

- [Repository](https://github.com/The-Power-0/PowerCast)
- [All releases](https://github.com/The-Power-0/PowerCast/releases)
- [Report an issue](https://github.com/The-Power-0/PowerCast/issues)
- [Integration guides](/integrations/)

## Technical guide

## Start here

PowerCast is the **Fire TV AirPlay receiver**. Your iPhone remains the music player; PowerCast receives the audio and turns your television into a dedicated Now Playing screen. It runs standalone, without a separate Apple Music Android app, Home Assistant integration or cloud artwork service.

| What you want to do | Where to start |
| --- | --- |
| Play Apple Music from an iPhone on your TV | [Download](#download) and follow [installation](#installation). |
| See the album cover, track and artist on your TV | [Now Playing](#now-playing). |
| Choose between several Fire TVs in your home | [Multi-room discovery](#multi-room-discovery). |
| Add PowerCast to a Home Assistant dashboard | [Home Assistant actions](#home-assistant--automations). |
| Verify your Fire TV is supported | [Compatibility](#compatibility). |

## Download {#download}

**[PowerCast GitHub Releases](https://github.com/The-Power-0/PowerCast/releases)** — download the official signed APK and SHA-256 checksum.

**Current release:** `0.14.1` (versionCode 1401), featuring the three-profile audio engine, all-channel stereo-style Party matrix, independent Flat/Boost/Reduction bass modes and the responsive Party Engine. The resilient playback buffer, package identity and existing signing key are preserved. Physical Fire TV validation is pending. A successful [Build and test workflow](https://github.com/The-Power-0/PowerCast/actions/workflows/build.yml) provides a universal ARMv7/ARM64 debug APK for testing; sign in to GitHub and open the **PowerCast-debug** artifact on a successful run.

[![Build and test](https://github.com/The-Power-0/PowerCast/actions/workflows/build.yml/badge.svg)](https://github.com/The-Power-0/PowerCast/actions/workflows/build.yml)

<details markdown="1">
<summary><strong>APK formats, updates and release details</strong></summary>

| Build | Purpose |
| --- | --- |
| **Official release** | `PowerCast-v0.14.1.apk` from GitHub Releases. A release includes checksum verification and a persistent signing key. |
| **Development artifact** | `app-debug.apk` inside the workflow's PowerCast-debug download. Intended for testing, not a stable update channel. |

Both APK variants target Android 9 (API 28) and include `armeabi-v7a` and `arm64-v8a` native libraries. No APK bundle or split installer is needed.

A matching package ID and signing certificate are required for an in-place update. A development APK may use a different signing key from an official release. If Android reports `INSTALL_FAILED_UPDATE_INCOMPATIBLE`, uninstalling an existing PowerCast installation may be necessary and will delete its local app data.

</details>

## Features

| | |
| --- | --- |
| **Native AirPlay playback** | Receive compatible sender audio through UxPlay, native ALAC/AAC-ELD decoding and a dedicated, recoverable AAudio writer; no Flutter or WebView. |
| **Now Playing** | Display the current song title, artist, album and cover art supplied by the sender. |
| **Adaptive artwork color** | Choose an album gradient, soft artwork or solid color background with configurable brightness and saturation (0.9.1). |
| **Visualizer** | Six modes, optimized packed stereo FFT, output-delay compensation, album-palette glows, spinning vinyl and configurable reactivity/frame rate. |
| **Matrix music profiles** | Stereo, Pro Logic Surround, and Pro Logic Party with independent bass EQ, adjustable rear cues and shared peak protection. |
| **Multi-room discovery** | Custom room names, stable per-install identities and automatic LAN rediscovery when Wi-Fi/Ethernet changes. |
| **TV-first design** | Landscape layout, large readable track information, custom launcher tile and a branded fallback when artwork is unavailable. |
| **Resource-conscious processing** | Bounded artwork payloads, downsampled decoding on a background worker, stale-result rejection and no continuous metadata polling. |
| **Home Assistant ready** | Launch using an existing Android TV ADB integration. No dedicated Home Assistant service or updater is required. |
| **Inherited video path** | Retains FirePlay's MediaCodec video and mirroring implementation; compatibility is sender- and device-dependent. |

## Now Playing {#now-playing}

**See the music, not just the source app.**

Start playback on your iPhone, select your PowerCast receiver in AirPlay, and keep controlling music from your phone. PowerCast displays the sender-provided track and album details; the background follows the current artwork's dominant color rather than being tied to the app's red branding.

| Sender provides | PowerCast displays |
| --- | --- |
| Track metadata | Title, artist and album |
| Cover artwork | Album cover and an artwork-derived background |
| No cover artwork | PowerCast emblem and a fallback color |
| No song metadata | Receiver state without invented track information |

Artwork and metadata availability depend on the sending app and the AirPlay session. PowerCast does not scrape lyrics, use your streaming account credentials or query a third-party metadata database.

### Visualizer (0.9.2 beta)

Open **Settings → Visualization** using the TV remote. Classic preserves the 0.9.1 experience and existing preferences.

| Mode | Experience |
| --- | --- |
| Classic | Static artwork, metadata and selected background |
| Atmosphere | Layered, smoothly drifting artwork-colored gradients |
| Vinyl | Turntable with a composited rotating record and album-art label, fixed reflections, metal platter and progress-driven tonearm; independent display-clock acceleration to 33⅓ RPM and coast-down |
| Spectrum | 24 gradient frequency bars with peak hold, soft reflections and track information |
| Night | Compact, low-brightness artwork and metadata, no animation |
| Party | Party Studio: bass and hi-hat edge rails, 24 independent vertical side meters, screenwide lower spectrum, and a tempo-driven four-swatch album gradient |

### Party Engine — hosting controls

Open the TV **Settings → Party** page and turn Party Mode on (or choose Party Mode in Display → Visualization). Menu or Select/OK on the playback screen opens the new full-screen control center. Use Up/Down to navigate, Right/Left to adjust values, OK to select, and Back to return to the category rail or close. Settings apply in place. Exit Party Mode restores the previous visualization.

- **Lounge:** subdued movement and accents for dinner or conversation.
- **Social (default):** balanced color and percussion response for gatherings.
- **Hype:** independent bass and hi-hat rails, 12 separated vertical meter segments on each physical HDMI edge, and a 24-band lower spectrum. Four artwork-derived swatches rotate continuously around the artwork and perimeter at a confidence-gated estimated tempo. Social and Lounge use restrained energy.
- **Auto:** smoothly adapts to sustained PCM energy and observed onset density over several seconds. No predicted beat flashes.
- **Visual intensity:** 0–100%; separate from audio volume and the other visualization modes.
- **Automatic look rotation:** smoothly morphs between Fluid perimeter, Spectrum emphasis and Soft halo after 45 seconds of audible playback; turn it off to select a fixed look. Rotation pauses during silence.
- **Album artwork colors:** on by default; turn off for the coordinated built-in palette.

Party Studio reserves a distinct lower spectrum band beneath a rounded album cover and editorial track details, with a progress timeline when the sender exposes it. The bottom rail responds to low-frequency energy and timed kicks; the top responds to high-frequency energy and independently queued hi-hat attacks. The two side banks and lower spectrum use actual FFT bands. Broad, edge-anchored HDMI zones use an opaque precomputed four-color sweep palette with an audio-dependent luminance floor. A four-color rotating gradient follows measured tempo (eight beats per revolution in Hype, slower in quieter profiles), stops in silence, and does not invent lighting triggers. Monochrome artwork yields its own shades or repeated colors. Three looks vary the lighting emphasis without restarting playback. The Govee bass hold (60–180 ms) and output-clock timing trim remain available. No additional RGB lights or Home Assistant are required.

### Adaptive PCM analysis (0.13.2)

A single packed 2048-point stereo FFT at 44.1 kHz, 512-sample hop (~11.6 ms; about 86 spectra/sec while receiving continuous audio), preserves opposite-phase stereo and full-band information. The new fixed-storage analyzer fuses log-band positive spectral flux, a local-frequency maximum to suppress moving-tone/vibrato artifacts, adaptive novelty statistics, and physical kick/snare/hat energy/rise gates. A confidence-scored interval tracker estimates tempo without inventing rhythmic events. Display AGC is separated from raw onset measurements. FFT-bin power is reused across bands; the hot path avoids per-bin square roots/logarithms and no longer invokes the previous aubio detector. Full inaudible windows skip the FFT. Time-stamped events retain the estimated output presentation clock.

**Settings → Audio → Party analysis** selects Adaptive PCM (new default) or the retained low-cost Legacy detector. Party targets the supported/requested cadence immediately (up to 60 FPS); other modes stay capped at 30. Audio faults still reduce visual workload immediately. The 30/24/15 FPS pressure protection and bounded 3 ms/four-hop analysis budget remain, with quicker Party recovery after clean audio checks. Adaptive PCM uses that 512-sample hop (~86 Hz), transfers each hop in bounded batches, and interpolates real playout-timestamped neighbors at display vsync. Future prefill bursts are retained rather than treated as stale. The worker discards stale analysis rather than delaying audio. Silence settles the renderer. Diagnostics show hosting profile, look, BPM, confidence, overruns, render cap and measured Party draw cadence (not HDMI scanout FPS). External HDMI/Govee latency and actual Fire TV sustained rendering require device testing.

**Research and credits:** the local-frequency maximum concept is based on Sebastian Böck and Gerhard Widmer, *Maximum Filter Vibrato Suppression for Onset Detection*, DAFx-13 (2013), as described in [librosa's SuperFlux example](https://librosa.org/doc-playground/latest/auto_examples/plot_superflux.html). Combining spectral-flux and energy novelty follows the approach discussed in the [Essentia onset detection tutorial](https://essentia.upf.edu/tutorial_rhythm_onsetdetection.html). PowerCast's compact detector is original C++ rather than a port of these libraries. Prior [aubio-ledfx](https://github.com/The-Power-0/PowerCast/tree/main/third_party/aubio-ledfx) and PFFFT source, revision and license notices are retained for historical attribution; the new analysis hot path does not call them.

The visualizer uses a nonblocking bounded native PCM tap after successful output writes. In 0.9.4, one packed 1024-point complex FFT replaces two independent channel FFTs while preserving stereo power, including opposite-phase signals. Atmosphere skips the 24 band conversions; Party and Spectrum use the complete spectrum; Vinyl needs only an activity signal and performs no FFT. Non-Party and legacy modes keep analysis on a bounded background worker (at most 30 Hz, Vinyl at most 20 Hz); Adaptive Party uses 11.6 ms hops and a 10 ms worker cadence. All modes keep analysis off the UI thread and render independently using Android Choreographer at the target display cadence. Vinyl follows the playback-first display cap; its compositor rotates just the cached record image. Spectrum analysis lowers with the renderer target, and only the latest due spectrum measurement is consumed. Legacy Party separately detects 10 ms PCM attacks in the accepted-output stream, queues timestamped events and uses the AAudio presentation estimate instead of Java poll time. The worker releases upcoming events to the display clock independently of FFT polling. Use Settings → Audio → Timing adjustment to trim in 25 ms steps near zero (negative = earlier, positive = later). External HDMI, display, Govee and receiver latency is not included in the AAudio estimate. Static modes and hidden/video screens disable analysis and frame callbacks; reactive modes settle, stop invalidating the screen, and reduce sampling to 5 Hz when no new audio arrives. Cached gradient shaders and bounded vinyl textures avoid per-frame bitmap allocations. Short output-write gaps no longer repeatedly stop the motor, and pre-write queue overflows no longer invalidate the accepted-output spectrum. Audio diagnostics expose current-session captured/delivered frame counts, measured analysis cadence, recent audio, RMS (zero for activity-only Vinyl), native Party beat count and render target. Actual Fire TV rendering throughput, GPU/thermal load, Govee response and perceived synchronization require physical testing.

### Audio profiles and bass modes (0.14.1)

Open **Settings → Audio → Audio profile** on the Fire TV. For the Pioneer VSX-D307 or a similar matrix receiver, use stereo PCM through the TV/DAC and select the receiver's standard Pro Logic mode. Disable additional virtual surround or stereo widening upstream. These are music-only processing profiles, independent of the Party visualizer.

| Profile | Intended sound |
| --- | --- |
| Stereo (default) | Original decoded stereo; bit-exact with Bass mode set to Flat. |
| Pro Logic Surround | The established balance- and transient-aware spatial processor enhances existing stereo ambience while retaining the original mono sum (Bass mode Flat). |
| Pro Logic Party | Full-mix center contribution plus a strong phase-encoded mono rear cue, including mono music, aimed at filling the room with music rather than cinematic separation. |

**Surround intensity:** 50%, 100% (default), 150%. **Bass mode:** independent Flat (default), Bass Boost (+4 dB low shelf), or Bass Reduction (-6 dB low shelf, ~175 Hz) in any playback profile. Reduction cuts bass before Party matrix encoding and linked peak protection to help reduce high-volume receiver load, without materially changing mids or highs. Upgrades preserve the old Bass Boost preference as Boost or Flat. DSP cannot guarantee prevention of analog amplifier or speaker clipping; reduce receiver volume if distortion persists. Changes ramp live and persist per receiver. Existing stereo preferences remain stereo; the old enhancement profiles migrate to Surround. Start in Party at 100%, then adjust for your room and receiver. Switch to Stereo with Bass mode Flat for already matrixed sources.

The Party matrix retains stereo direct contributions, adds a combined center mix to both encoded channels, and adds a band-limited quadrature rear cue to one channel while subtracting it from the other. A fixed 127-frame (~2.9 ms) alignment delay in Party aligns the front channels with the antisymmetric Hilbert filter. The linked sample-peak limiter uses identical gain on both channels and a -0.5 dBFS wet ceiling; no lookahead buffer or new codec is used. The writer remains allocation-free and applies DSP once per PCM block before partial writes. Mirroring bypasses the DSP immediately, and flush/reopen clears its state.

This is original stereo matrix-compatible processing, **not** a licensed Dolby encoder, discrete 5.1, or guaranteed equal full-band playback from all speakers. Pro Logic I's rear pair shares a band-limited mono channel. The passive sum/difference reference tests validate encoded cues, not the Pioneer's proprietary steering. Actual decoded loudness, tonal balance and sustained Fire TV performance still require physical validation. Match perceived volume when comparing profiles and start with a moderate receiver volume.

### Audio & performance (0.9.4 beta)

Open **Settings → Audio & performance**. The native audio writer starts on the first audio input and opens hardware only when decoded PCM arrives. A fixed 32,768-frame stereo PCM FIFO (128 KiB, about 743 ms maximum) separates decoding from blocking AAudio writes. It drains immediately and is not an additional prebuffer target. Partial writes retry the unaccepted remainder. Sustained output failure causes bounded retries (250 ms to 4 seconds) and can discard stale or oldest audio to prevent unlimited delay. The receiver remains available; there may be an audible gap while hardware recovers. On sender flush/seek, queued PCM and codec/sink state are reset. After five seconds without PCM, the hardware output closes and reopens automatically on new audio.

| Music buffer profile | Requested starting size |
| --- | --- |
| Balanced (default) | 250 ms |
| Low latency | 125 ms |
| Resilient | 350 ms |

The actual AAudio buffer is device-dependent. For ALAC music, measured platform XRuns grow the buffer conservatively (up to 500 ms within device capacity), then sustained stable output lets it shrink toward its configured target. Changes apply the next time the audio output opens; AAC mirroring keeps the inherited 250 ms target to avoid intentional A/V timing changes. The 0.9.4 buffer update does not alter PCM; the optional 0.9.5 spatial processor above is independent of the buffer profile. There is no new resampler or multichannel codec.

**Visualizer sync:** automatic mode estimates sink presentation delay from AAudio timestamps or consumption counters and delays the visual history accordingly; apply a -200 to +500 ms trim. Manual mode accepts 0 to 500 ms. This compensates the graphics only, not sender audio/mirroring timing. The estimate is not a measurement of TV/HDMI/AVR/Govee or acoustic delay.

**Audio diagnostics:** read output state, sink buffer size, queued PCM, estimated output delay, recoveries, platform XRuns, handled short writes, errors and dropped frames. The snapshot is on demand; XRuns can include intentional pauses. No always-on diagnostic UI polling.

### Display settings

Open **Settings** from the idle screen or Now Playing, or use Menu on your Fire TV remote. When minimal mode is enabled, press Select/OK or Menu to access settings again.

- **Album gradient:** a multi-color background derived from the cover.
- **Soft artwork:** a very small, filtered copy of the art fills the screen; no video or full-screen blur rendering.
- **Solid color:** a single artwork-derived background.
- Choose brightness (25/50/75/100%), saturation (0/70/100/130%), transitions and minimal interface. Preferences persist on each Fire TV.
- Progress/duration appear only when the sender supplies valid RTP progress. The display estimates position from received audio timestamps and does not provide seeking controls. It may freeze pending a fresh sender report after a seek or pause.

<details markdown="1">
<summary><strong>How the native receiver handles updates</strong></summary>

AirPlay's DMAP metadata and cover-art callbacks are surfaced from the inherited C/C++ receiver into the Kotlin interface. The app parses bounded metadata, decodes cover art on a background worker and computes its dominant color with a quantized histogram. The UI uses automatically contrasting text for dark or light covers.

The receiver doesn't need to re-render a video background or periodically poll the sender. In 0.9.1, it extracts a second distinct artwork color, uses a tiny filtered artwork thumbnail for the soft background option, and animates only short transitions. Identical artwork packets skip decoding. A once-per-second UI update reads the native RTP clock only while valid progress is visible; actual audio/video decoding is unchanged. Real hardware testing is still needed to verify rapid track transitions, artwork arrival order, timeline accuracy and long-running performance.

</details>

<div class="doc-callout" markdown="1">

**YOUR IPHONE** → **AIRPLAY OVER YOUR LAN** → **POWERCAST ON YOUR FIRE TV**

</div>

## Multi-room discovery {#multi-room-discovery}

Install PowerCast independently on each Fire TV. Each installation advertises a receiver name with a unique suffix, such as `PowerCast-XXXX`. Open **Settings → Receiver settings → Receiver name** to choose a unique room name (e.g. PowerCast Living Room, PowerCast Bedroom or PowerCast Game Room). Saving or resetting the name restarts the receiver; the installation ID and pairing key are preserved.

The foreground service monitors Wi-Fi and Ethernet link changes and rebuilds the advertisements and receiver when the LAN address changes. Temporary bind or discovery failures retry at 2, 4, 8, 16, 32 and then 60 second intervals. No constant network polling is needed when callbacks are available and discovery is healthy.

**Start at boot / automatic recovery** controls boot, app-update and periodic WorkManager starts (15-minute best-effort fallback). **Open TV display when casting** controls automatic foreground activity launch without stopping the audio receiver. Both are on by default. Turning off automatic starts does not stop an already-running receiver. Fire OS can restrict background service or activity starts; open the app manually if needed.

### Remote playback controls

During audio playback, use the media buttons on a supported remote or **Settings → Playback controls** for previous track, play/pause and next track. These are best-effort DACP commands, only when the sender supplies credentials and advertises a matching IPv4 DACP service on the LAN. PowerCast validates the source IP and does not persist credentials or follow HTTP redirects. If the sender does not support this feature, continue controlling playback from the iPhone. Fire OS may intercept hardware media keys; the on-screen menu is an alternative. No sender auto-reconnection or multi-room audio sync is guaranteed.

- No shared central receiver server.
- No duplicate default receiver identity across devices.
- No automatic synchronization or room-to-room handoff claim: selecting multiple simultaneous AirPlay destinations depends on sender and protocol compatibility.

PowerCast and FirePlay use the same receiver port (7000). They can have separate app IDs on the same Fire TV, but their receiver services must not run at the same time.

## Compatibility {#compatibility}

PowerCast targets **Fire OS 7 and Fire OS 8**, with Android 9 / API 28 as its minimum supported SDK.

| Device | Platform | Native ABI | Validation |
| --- | --- | --- | --- |
| Fire TV Stick Lite (AFTSS) | Fire OS 7 / Android 9 | ARMv7 | Build target; hardware validation pending |
| Fire TV Stick 4K Plus (AFTMA08C15) | Fire OS 8 / Android 11 | ARMv7 | Build target; hardware validation pending |
| Other compatible Android TV devices | Android 9+ | ARMv7 or ARM64 | Build target; hardware validation pending |

FirePlay's existing receiver has been tested upstream on Fire OS 7, but PowerCast requires independent hardware testing. The native libraries, application ID, SDK floor and APK signature are checked by CI. That does not establish that every sender or playback format is supported. FairPlay DRM-protected video is not supported.

## Installation {#installation}

1. Put your iPhone and Fire TV on the same network, with local multicast/mDNS traffic permitted.
2. Stop FirePlay or another receiver already using port 7000.
3. Enable ADB debugging on the Fire TV, then sideload a compatible PowerCast APK.
4. Open PowerCast once, note its receiver name and select that receiver from the AirPlay picker on the iPhone.

<details markdown="1">
<summary><strong>ADB installation and app launch</strong></summary>

APK filenames below are examples; use the name of the signed release or development APK you actually downloaded.

~~~bash
adb connect <fire-tv-ip>:5555
adb install -r <powercast-apk>
adb shell am start -n com.power.powercast/org.fireplay.MainActivity
~~~

If Fire OS restricts launching a background activity automatically, open PowerCast manually from your launcher.

</details>

## Home Assistant & automations {#home-assistant--automations}

PowerCast works with the **existing Android TV ADB integration**. Use a dashboard button or automation to launch it when you want a music display.

~~~yaml
action: androidtv.adb_command
target:
  entity_id: media_player.your_fire_tv
data:
  command: am start -n com.power.powercast/org.fireplay.MainActivity
~~~

| Identifier | Value |
| --- | --- |
| Application package | `com.power.powercast` |
| Launch component | `com.power.powercast/org.fireplay.MainActivity` |
| Receiver | Local AirPlay, port 7000 |

PowerCast receives music independently of Home Assistant. No new custom integration or automatic updater is required.

## Development

The application retains FirePlay's native C/C++ receiver and Kotlin Android architecture.

<details markdown="1">
<summary><strong>Build from source, tests and signing</strong></summary>

Requirements: JDK 17, Gradle 8.7, Android SDK 34, NDK 27.3.13750724 and CMake 3.22.1.

~~~bash
git clone https://github.com/The-Power-0/PowerCast.git
cd PowerCast
bash scripts/test-metadata.sh
bash scripts/fetch-openssl.sh
gradle :app:assembleDebug --no-daemon
~~~

Debug output: `app/build/outputs/apk/debug/app-debug.apk`.

The [build workflow](https://github.com/The-Power-0/PowerCast/actions/workflows/build.yml) runs JVM metadata, palette, timeline and dynamics tests plus native FFT/concurrency tests, compiles the APK, verifies both ABIs and validates the package, minimum Android SDK and signature. See [TESTING.md](https://github.com/The-Power-0/PowerCast/blob/main/docs/TESTING.md) for the physical-device test checklist.

Official release tags must match the Gradle version. Maintainers can also dispatch the release workflow from `main` with the exact versionName. Releases use the repository's persistent `PC_RELEASE_SIGNING` secret and publish SHA-256 checksums. See [release documentation](https://github.com/The-Power-0/PowerCast/blob/main/docs/releasing.md) for the maintainer procedure. Never commit a signing key or password.

</details>

## The Power ecosystem

PowerCast is the music receiver in the same Fire TV-focused software family.

| Project | Purpose |
| --- | --- |
| [PowerPlay](https://github.com/The-Power-0/PowerPlay) | Plex playback, PowerShuffle and TV audio calibration. |
| [PowerLink](https://github.com/The-Power-0/PowerLink) | Home Assistant companion for PowerPlay and room-to-room playback. |
| [PowerLauncher](https://github.com/The-Power-0/PowerLauncher) | Native customizable Fire TV home screen. |
| [PowerBackdrop](https://github.com/The-Power-0/PowerBackdrop) | Centralized wallpaper management in Home Assistant. |
| **PowerCast** | Native AirPlay music receiver and artwork-driven Now Playing screen. |

See [brand assets](https://github.com/The-Power-0/PowerCast/blob/main/branding/README.md) for the coordinated Vinyl Cast artwork and editable vector masters.

## Credits & license

PowerCast is based on [FirePlay](https://github.com/jimnoneill/FirePlay) by Jamey O'Neill and contributors. The native receiver derives from [UxPlay](https://github.com/FDH2/UxPlay) and also uses Apple's open-source [ALAC decoder](https://github.com/macosforge/alac), [libplist](https://github.com/libimobiledevice/libplist), [KDAB/android_openssl](https://github.com/KDAB/android_openssl) and [JmDNS](https://github.com/jmdns/jmdns).

Original project history and third-party licensing remain in the repository. PowerCast is an independent interoperability project and does not attempt to circumvent DRM.

Licensed under **GPL-3.0**. See [LICENSE](https://github.com/The-Power-0/PowerCast/blob/main/LICENSE).

[Report an issue](https://github.com/The-Power-0/PowerCast/issues) · [View the changelog](https://github.com/The-Power-0/PowerCast/blob/main/CHANGELOG.md) · [View source](https://github.com/The-Power-0/PowerCast)
{% endraw %}
