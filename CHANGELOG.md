# Changes

## 0.8.0

- First English release for the Japanese Sega Saturn GS-9088 V1.001 disc. Includes translated dialogue, menus, artwork, results, spoken cutscenes and credits.
- Added the full Track 1 xdelta and Retro Trans Automatic metadata. The game data and patch bytes match the tested 0.1.6 build. Only the release packaging and documentation changed.

## 0.1.6

- B02. Translated the three shared shooting results labels in SPR/RES.BIN. Preserve the original sprite sizes, directory and palette.

## 0.1.5

- B01. Translated the shared Start instruction in the Shooting and Adventure Key Assign tabs (KEYA_007.DG2).

## 0.1.4

- Translated the five-second KARI placeholder found while inspecting silent movies. Checked the English card on all 151 frames. Twenty movies now have English edits.
- Verified all 28,742 edited movie frames, 25,492,936 audio bytes, 1,019 disc files and the xdelta round trip. Tested New Game and previewed CG25, CG27 and DEMO1 in the corresponding 240 x 180 player in muted Ymir.

## 0.1.3

- Translated the memory terminal message in CG25 and three character names in DEMO1. Included the entire displayed terminal message in the frame comparison.
- Verified 177 files changed, 121,322 rebuilt sectors and a byte-identical patch round trip.

## 0.1.2

- Added 184 timed English subtitles across 16 spoken movies and 17 English cards in each of the two credit sequences. Preserved audio, sample times and file lengths.
- Localized seven annotated pose variants. Added movie packing, frame verification and optional native sector parity generation.
- Re-extracted all 1,019 files, checked the patch round trip and tested the prologue, combat transition and a debug preview of STAFF in muted Ymir.

## 0.1.1

- Fixed the SH-2 renderer return branch that corrupted neighboring sprites on two-line pages. Changed the text palette to white.
- Added 19 packed location labels, English title graphics and two placeholder exit screens. Now 148 modified graphic files.
- Verified fresh boot, combat entry, adventure preview, save and load, navigation and a maximum-width line. Reapplied the patch and matched the rebuilt Track 1 byte for byte.

## 0.1.0

- Initial English test. Added raw disc extraction, annotated string inventory, 1,000 English records, precomposed proportional text and 142 translated graphics. Added debugger scripts and headless replay routes.
- Superseded after a two-line rendering fault. The archived xdelta is for regression work only.
