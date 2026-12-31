---
layout: default
title: "8PM SMBR2"
description: "Offline multiplayer mod for Super Bomberman R 2 with a shared Joy-Con Left controller profile."
project: "8PM-SMBR2"
permalink: /projects/8pm-smbr2/
---
{% raw %}
**Release checked:** [v0.7](https://github.com/The-Power-0/8PM-SMBR2/releases/tag/v0.7). Use the release ZIP with your own 1.3.2 copy on Ryubing. Keep the shared eight Joy-Con Left device assignments. Eight-player movement was playtested in v0.6; v0.7 battle actions need live testing.

Unofficial offline fan mod; not affiliated with Konami. No game binaries, saves or personal emulator configurations included.

## Quick links

- [Repository](https://github.com/The-Power-0/8PM-SMBR2)
- [All releases](https://github.com/The-Power-0/8PM-SMBR2/releases)
- [Report an issue](https://github.com/The-Power-0/8PM-SMBR2/issues)
- [Integration guides](/integrations/)

## Technical guide

**Super Bomberman R 2 v1.3.2 — v0.7 experimental.**

Download the latest release ZIP. The v0.6 playtest confirmed eight independent players moving in battle; the v0.7 battle-action fix is simulated, not yet live-confirmed.
Designed for the same eight Joy-Con Left QR Controller assignments used by
the working Party Golf Auto8 v0.4 setup. No changes to Ryubing Config.json.

Game title ID (from supplied NPDM): 0100B87017D94000
Main NSO build ID:
68878C9E795F000A25D8A6E3D786B48400000000000000000000000000000000

## INSTALL
1. Close the running game. Leave the shared Ryubing controller setup alone.
2. Right-click Super Bomberman R 2 in Ryubing > Open Mods Directory.
3. Remove the previous v0.6 mod folder (not the game or save), then copy
   the "Super Bomberman R 2 Auto8 Joy-Con" folder into that directory.
   Its exefs directory must contain the build-ID-named .ips file.
4. Keep Party Golf's existing mod and its eight distinct Joy-Con Left
   device assignments. Do not import a new Ryubing profile or Config.json.
5. Optional: import the included QR Controller HTML using your existing
   custom-controller workflow. Your previous Bomberman QR layout also works
   as an input source. The revised one labels the fixed native battle actions.
6. Connect all eight QR Controller devices before launching Ryubing/game.
   Each slot must remain a distinct virtual DS4 / SDL controller.
7. Launch docked. The informational autosave warning should no longer
   appear. Use the A / SELECT button on a phone to advance the title.
   Choose Battle Offline > Standard. Manually change player capacity to 8
   using the original game settings. Native lobby initialization is restored.
   The patch refreshes the player/CPU assignment
   based on connected slots when the offline room resets.
8. If the Players grid is selected, tap B or MENU / BACK (Minus). At the
   left edge of the grid, release the stick and tap left as another escape.
   Then move up to Begin Battle and tap A. Each player should select/ready
   their own character using their own stick and A/B buttons.
   During the round, verify all eight independently move and use actions.

## BUTTONS (same existing Ryubing mapping as Party Golf)
  Host Cross    -> Joy-Con DpadDown  -> Nintendo A / select
  Host Circle   -> Joy-Con DpadLeft  -> Nintendo B / back
  Host Square   -> Joy-Con DpadUp    -> Nintendo Y
  Host Triangle -> Joy-Con DpadRight -> Nintendo X
  Host L1/R1    -> Joy-Con SL/SR (HOLD JOIN sends both as fallback)
  Host Select   -> Joy-Con Minus
  Host left stick -> movement; game-specific rotation removed.
Battle: A = place/lift/throw bomb; B = character skill;
        X = stop; Y = punch. Actions depend on available abilities.
Menus: A = select; B = back; stick = navigate.
Players grid: B or Minus exits directly; a fresh left deflection on
  the first column is a third escape route. Hold-to-cycle player types
  in this grid is disabled; tap A uses the original slot operation.
Sidebar: Minus sends the native controller-settings utility action.
In offline battle, MENU / BACK (Minus) pauses/resumes from any phone.
B is reserved for the character skill in battle.
The patch uses the default game action assignments for the supported PAD
control entries while active, overriding saved custom bindings for those
entries without modifying the save.
Try Nintendo X when the in-game prompt highlights the top face button.
No motion controls are required for the stick correction.

## WHAT THE PATCH DOES
- Uses the game's existing 8 native Npad IDs and single left Joy-Con style.
- Removes the extra 90-degree movement transform on Joy-Con Left only.
- Preserves D-pad-as-face mapping and accepts equivalent native face bits.
- Rechecks actual controller connectivity when offline room player slots
  reset; connected slots become Human, missing slots remain CPU, and slots
  outside the mode capacity remain NONE. The game's own P1 rule is retained.
- Skips only the already-read startup autosave warning. Autosave itself,
  error dialogs, and other safety/confirmation logic are unchanged.
- Shared confirm/back and title advance read fresh normalized A/B trigger
  bits directly from each connected player input slot, rather than saved
  KeyConfig mappings. All four shared menu directions now read normalized analog stick flags
  directly from all eight slots, including held-stick repeat scrolling.
  Other shared menu utility actions retain native event handling.
- Native PAD movement mappings accept both analog-direction and original
  D-pad flags. Native character-selection and battle action mappings use
  the game's default A/B/X/Y assignments for these control entries.
- Common UI no longer depends on a particular controller being P1, even
  when the generic input module selects a different controller index.
- Leaves individual character-selection and gameplay calls indexed to their
  own player. No global merging of gameplay inputs.
- Does not fake connected devices, force a system applet result, or suppress
  actual disconnection recovery. If all 8 are already registered, the
  native game should not need the pairing applet. HOLD JOIN remains a fallback.
- Does not auto-enter a match or change the selected rules/mode. Resetting
  room info may reassign a manually chosen CPU slot to Human if connected.
- This is intended for offline multiplayer, not online play.

## v0.7 BATTLE ACTION FIX
- The native battle-command reader now builds its seven core action events
  directly from the same per-slot normalized input data as character select.
- A press = place/throw; A hold = lift; B press/release = skill begin/end;
  X press = stop; Y press = punch. Native eligibility, delay, state gates,
  game rules and the per-player command target are unchanged. Native
  supplemental appeal/speech events remain in the same player slot.
- Offline round intro, active battle and pause panel use raw Minus from
  any phone for pause/resume. The alternate battle cancel-to-pause is also
  mapped to Minus so it does not conflict with B skill.
- Character standby Y utility is routed to the same player, not merged.
- Previous menu, pairing, eight independent sticks, character selection
  and original player capacity logic are unchanged.

## STATE REVIEW AND PLAYTEST CHECKLIST
  [Already reported working on v0.6] title, offline mode, player management,
    manual eight-player capacity, Begin Battle, individual character and
    color selection, ready, live battle movement.
  [New implementation / static checks] READY and BATTLE player-command
    gating, ordinary bombs, held lift, power-up-dependent punch/stop, skill
    press and release, OOF throw action, pause/resume.
  [Retained / needs live testing] standard battle results, round interval,
    rematch and return to lobby via common UI. The end-round wait still
    calls the same battle input controller. Native disconnection recovery
    is unchanged. Specialized battle modes, unlocks and supplemental
    UI-only battle listeners have not been live-tested.

## v0.6 CHARACTER SELECT FIX
- Corrects the fallback face-bit translation for the shared Party Golf
  profile: native A (host Circle) becomes normalized B; native B (host
  Cross) becomes normalized A. The left D-pad representation is unchanged.
  When both representations are reported, they no longer generate opposite
  actions. X/Y are unchanged.
- After a player submits, cancel cannot run for that player in the same
  frame. This preserves the native state transitions, movement, and B-only
  cancellation.
- All other v0.5 instructions are unchanged; manually choose 8 slots.

## v0.5 ROLLBACK
- Removed only the automatic eight-slot initialization change from v0.4.
  The original game capacity handling is fully restored. Select eight manually.
- Retains all v0.4 controller fixes and the previously working connected-slot
  assignment logic. No input handling or configuration changes in this version.

## RETAINED FROM v0.4
- Native player-grid cancellation is called directly when selected and
  input is active, using B or Minus from any connected slot. It consumes
  the relevant fresh trigger bits once to avoid double-cancelling.
- At the leftmost column, a new left stick deflection also exits the grid.
- Shared repeat submit uses physical held A; sidebar/character-band
  utility uses physical Minus instead of relying on saved pad bindings.
- Individual character-selection calls explicitly query their own raw
  A/B and stick direction triggers. A fresh stick deflection is one
  selection step. Native battle action and movement lookup stays per-slot.
- Existing v0.3 per-player battle mappings are retained, including the
  default binding override; no shared battle inputs.

## VALIDATION / LIMITATIONS
v0.7: verified actual encoded bridge instructions against 22,627
input cases, including eight distinct players, 256 transitions per phone,
held/pressed/released buttons, inactive and missing arrays, and absent
native event flags. Regression tests for earlier menu and movement code
passed. This is static/simulated verification; no emulator was run here.

v0.6 verifies 256 combinations of host button representations and the
exclusive submit branch. The only changes from v0.5 are three instruction
words. The tests are static/simulated, not Ryubing gameplay.

For v0.5, verified that all 11 capacity initialization patch records are removed;
all 187 remaining records and executable bytes outside these 11 words are
identical to v0.4. The original capacity instructions are restored.
The v0.4 restricted instruction interpreter passed 62,730 shared/indexed input-reader cases, 3,180 PAD mask cases and
51,200 native event-isolation cases. A high-level model passed 2,592
grid-mask/one-shot cases. These
are simulated checks, not gameplay tests. Actual controller input, the
lobby, character selection and all eight simultaneous battle controls
must be verified in Ryubing. If the patch does not load, check the build
ID, log and make sure only one Auto8 folder is enabled.
Do not rename the IPS file to target a different game build.

## ROLLBACK
Close the game and disable/remove only the "Super Bomberman R 2 Auto8
Joy-Con" mod directory. No original game file, save, or shared Ryubing
configuration is overwritten. The QR layout is optional.

## Source and reproducible build

`patch.json` contains the annotated replacement words for the latest patch (234 records), not the original game binary. `build.py` checks the SHA-256 of the original IPS and creates an install ZIP with the same patch and QR layout. Run `python build.py` and `python test_bridge.py` with Python 3. See [CONTROLLER-MAPPING.md](https://github.com/The-Power-0/8PM-SMBR2/blob/main/CONTROLLER-MAPPING.md) for the shared profile.

Only the latest version is distributed. No game binaries, saves or machine-specific settings are included. Use a legally obtained copy. This is an unofficial offline multiplayer mod, not affiliated with Konami.

## License and attribution

The copyrightable project-authored software contributions are offered under [GPL-3.0-only](https://github.com/The-Power-0/8PM-SMBR2/blob/main/LICENSE). Third-party materials retain their own terms. See [NOTICE](https://github.com/The-Power-0/8PM-SMBR2/blob/main/NOTICE), [third-party notices](https://github.com/The-Power-0/8PM-SMBR2/blob/main/THIRD_PARTY_NOTICES.md), [asset provenance](https://github.com/The-Power-0/8PM-SMBR2/blob/main/ASSET_PROVENANCE.md), [project identity](https://github.com/The-Power-0/8PM-SMBR2/blob/main/TRADEMARKS.md), and [contribution guidance](https://github.com/The-Power-0/8PM-SMBR2/blob/main/CONTRIBUTING.md). This license does not grant rights to the games, their assets, third-party trademarks or material the project does not own. See the [family licensing policy](https://github.com/The-Power-0/The-Power-0/blob/main/LICENSING.md).

Future install ZIPs include the license and provenance notices plus the editable patch source under `source/`. Existing version tags and previously published files remain unchanged.
{% endraw %}
