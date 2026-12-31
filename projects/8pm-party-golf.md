---
layout: default
title: "8PM Party Golf"
description: "Local eight-controller mod with automatic 8P selection and shared menu control."
project: "8PM-Party-Golf"
permalink: /projects/8pm-party-golf/
---
{% raw %}
**Release checked:** [v0.4](https://github.com/The-Power-0/8PM-Party-Golf/releases/tag/v0.4). Install the mod ZIP in Ryubing for your own compatible game copy and use eight separate Joy-Con Left device assignments. Eight individually controlled players were confirmed; full round lifecycle and rulesets remain unverified.

Unofficial fan mod. No original game files or personal emulator configurations included.

## Quick links

- [Repository](https://github.com/The-Power-0/8PM-Party-Golf)
- [All releases](https://github.com/The-Power-0/8PM-Party-Golf/releases)
- [Report an issue](https://github.com/The-Power-0/8PM-Party-Golf/issues)
- [Integration guides](/integrations/)

## Technical guide

**v0.4 — experimental, eight-player gameplay confirmed by the developer.**

Play Party Golf with eight independent left Joy-Con controllers in Ryubing, including virtual controllers driven by phones through QR Controller. The mod automatically activates the game's eight-player mode and lets any connected player navigate shared menus, without requiring a different emulator input profile from 8PM SMBR2.

## Install

1. Download the latest release ZIP and extract it.
2. Close the game. Right-click Party Golf in Ryubing and select **Open Mods Directory**.
3. Disable older Auto8 mods. Copy the `Party Golf Auto8 Joy-Con` folder into the mods directory with its `exefs` subfolder intact.
4. Follow [CONTROLLER-MAPPING.md](https://github.com/The-Power-0/8PM-Party-Golf/blob/main/CONTROLLER-MAPPING.md); use eight distinct Joy-Con Left devices, docked mode.
5. Load the included Party Golf HTML in QR Controller and launch the game. The eight-player toggle should run automatically when the menu initializes.

The stick aims, Cross shoots/selects, Circle backs out, and the other face buttons retain their game actions. SL/SR and Minus are available.

## Compatibility

The IPS is specific to main NSO build ID `EC24DE9830E0AA4C81A70CC62A8FF0F100000000000000000000000000000000`. Do not rename the patch for a different build. No original game files or personal emulator config are included. Use a legally obtained copy of the game. Unofficial, not affiliated with the game's developers.

## Implementation and progress

- Expanded controller/profile/state arrays, device registration and lookup to eight independent entries.
- Enabled individual left Joy-Con style and remapped directional face buttons to native actions.
- Routed shared menu actions from all eight players while keeping gameplay input indexed per player.
- v0.4 invokes the game's native eight-player toggle once when menus are ready, after its settings initializer resets the player count. It avoids flipping back to four and skips the toggle confirmation popup.
- Developer playtest: auto eight-player mode worked, a game started, and all eight players were individually controllable. Complete rounds, rematches and every ruleset have not been independently verified.

## Source and reproducible build

`patch.json` is the annotated replacement-word source for the latest IPS (524 records). Addresses are main NSO-relative; the patch writer adds the 0x100 file offset. `build.py` emits the original byte-identical IPS and install ZIP using Python 3's standard library. The SHA-256 is checked during build. The QR layout source is `qr-controller.html`.

```sh
python build.py
```

Output: `dist/8PM-Party-Golf-v0.4.zip`. Only the latest patch is maintained here; earlier experiments are not shipped.

## Rollback

Close the game and disable or remove this mod folder. Restore your backed-up emulator configuration only if you changed it. No original game file or save is overwritten.

## License and attribution

The copyrightable project-authored software contributions are offered under [GPL-3.0-only](https://github.com/The-Power-0/8PM-Party-Golf/blob/main/LICENSE). Third-party materials retain their own terms. See [NOTICE](https://github.com/The-Power-0/8PM-Party-Golf/blob/main/NOTICE), [third-party notices](https://github.com/The-Power-0/8PM-Party-Golf/blob/main/THIRD_PARTY_NOTICES.md), [asset provenance](https://github.com/The-Power-0/8PM-Party-Golf/blob/main/ASSET_PROVENANCE.md), [project identity](https://github.com/The-Power-0/8PM-Party-Golf/blob/main/TRADEMARKS.md), and [contribution guidance](https://github.com/The-Power-0/8PM-Party-Golf/blob/main/CONTRIBUTING.md). This license does not grant rights to the games, their assets, third-party trademarks or material the project does not own. See the [family licensing policy](https://github.com/The-Power-0/The-Power-0/blob/main/LICENSING.md).

Future install ZIPs include the license and provenance notices plus the editable patch source under `source/`. Existing version tags and previously published files remain unchanged.
{% endraw %}
