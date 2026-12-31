# Mechanical Violator Hakaider — Last Judgement — translation project

An English fan translation of the Japanese Sega Saturn game **Mechanical Violator Hakaider — Last Judgement** (GS-9088, V1.001). The patch translates the adventure dialogue, menus and shooting results, adds English subtitles to spoken cutscenes and keeps the original Japanese audio.

## Contribute

We need help proofreading dialogue, checking the spelling of names in the credits and testing later routes on Saturn hardware. Join the [Retro Trans Discord](https://discord.gg/nZBZfTDfCP). For a bug report, include the build number, where you were in the game, a screenshot and the steps to reproduce it.

## Play it

[Download v0.8.0](https://github.com/retro-trans/Mechanical-Violator-Hakaider-Last-Judgement/releases/tag/v0.8.0) for the Japanese Sega Saturn edition. This first release includes the English script, interface, subtitles and credits.

### Apply

| Supported input | Full patch |
| --- | --- |
| Japan, GS-9088 V1.001, raw Track 1 BIN, 568,516,032 bytes | [Hakaider-EN-0.8.0.xdelta](https://github.com/retro-trans/Mechanical-Violator-Hakaider-Last-Judgement/releases/download/v0.8.0/Hakaider-EN-0.8.0.xdelta) |

Start with your original three-track BIN/CUE dump. The SHA-256 of Track 1 must be `71beef1f9d643e1408173d5d50fc58e64fa1467227838fea76be850ab1eabc2d`. Other editions and previously patched inputs are untested.

In [Retro Trans](https://github.com/retro-trans/retro-trans-tools/releases/latest), refresh the catalog in Automatic, select the original Track 1 BIN and choose v0.8.0. Save the result under the original filename in a new folder, copy in the CUE and both unchanged audio tracks, then open the CUE.

For manual installation with xdelta3 on your PATH and the downloaded patch in `work/output`, run this PowerShell example from the project root. Use a fresh destination folder.

```powershell
$game = 'Mechanical Violator Hakaider - Last Judgement (Japan)'
New-Item -ItemType Directory -Path English -ErrorAction Stop
xdelta3 -d -s "$game (Track 1).bin" "work/output/Hakaider-EN-0.8.0.xdelta" "English/$game (Track 1).bin"
if ($LASTEXITCODE) { throw 'Patch failed' }
Copy-Item -LiteralPath "$game (Track 2).bin","$game (Track 3).bin","$game.cue" -Destination English
Get-FileHash -LiteralPath "English/$game (Track 1).bin"
```

Open the CUE in `English`. Keep both audio tracks beside it. See [checksums and build notes](docs/build.md) for all four original files and the tested output. System RAM saves worked in the byte-identical 0.1.6 test build across a soft reset. Back up older saves before testing. Compatibility with Japanese or earlier patch saves is unverified.

## Check the translation

Search the [English line report](docs/coverage.json) by phrase or record ID. After building, run `py -3.11 tools/inspect_line.py 4:11675` to see the text, its rendered width and the locations that reference it. The tool checks the pointers and pixels against the rebuilt disc.

## Translate it

Follow the [editing and build guide](docs/build.md). Put your own BIN/CUE files at the repository root. Extract once, then edit the [English JSON files](work/translation/en) in place. Keep dialogue rows in their original order.

```powershell
py -3.11 tools/disc.py --write
py -3.11 -X utf8 tools/extract.py --write
# Edit the English files before building.
py -3.11 tools/cpk.py --all --write
py -3.11 tools/credits.py --write
py -3.11 tools/movie_audit.py --all --write
py -3.11 tools/build.py --write
py -3.11 tools/audit.py
```

Check each command for errors before continuing. The builder writes a playable CUE set and a patch to `work/output`, then verifies the patch against the rebuilt Track 1.

## What is here

| Path | Contents |
| --- | --- |
| [work/translation/en](work/translation/en) | Dialogue, menus, subtitle timings, terminal text and credit cards |
| [work/glossary](work/glossary) | Names, places, items and terminology |
| [tools](tools) | Disc extraction, text rendering, graphics, Cinepak editing and verification |
| [docs](docs) | Build instructions, technical notes, manifests and editorial reviews |
| [CHANGELOG.md](CHANGELOG.md) | Build history and fixes |

## Using these tools

The tested environment uses Python 3.11 on Windows, Arial Bold, Pillow, NumPy, PyAV, OpenCV and xdelta3. Install the Python dependencies with `py -3.11 -m pip install Pillow numpy av opencv-python`. Set `$env:XDELTA` to the full path of xdelta3 or place it at `work/emulator/xdelta3.exe`. Run `py -3.11 tools/strip_jp.py` before committing to check the English files. Keep source extractions, playtest data and built images local.

## Do not sell this

Supply your own copy of the game. Noncommercial forks, improvements and further translations are welcome with credit. Original tools use PolyForm Noncommercial 1.0.0. The translation, glossary, documentation and original translation content in patches use CC BY-NC 4.0. See [the license and attribution requirements](LICENSE.md).

## Credits

- **pow** — project lead.
- AI assistance covered translation, editorial review, tool development and emulator playtesting. The speech review used faster-whisper.
- [Ymir](https://github.com/headless-emu/ymir) for Saturn testing, xdelta3 for patching and Arial Bold for English lettering. No font files are included.
- The [social preview](docs/social-preview.jpg) uses the Japanese [Saturn cover](https://github.com/libretro-thumbnails/Sega_-_Saturn/blob/master/Named_Boxarts/Mechanical%20Violator%20Hakaider%20-%20Last%20Judgement%20%28Japan%29.png).

## Status

Build 0.8.0 covers 1,000 text records, 156 DG2 graphics, the combat results sprites, 184 spoken cues across 16 movies and both credit sequences. The [movie review](docs/movies0.md) lists provisional name readings. Subtitles cover the bottom of the image during spoken clips.

The [playtest](docs/playtest.md) reached VS Ant Gray after three scored stages in Ymir with temporary life refills. Those refills are absent from the patch. Later routes, cartridge saves, light-gun calibration and original hardware still need testing. The editorial reviews are AI-assisted. Human proofreading progress has not been measured. See the [changelog](CHANGELOG.md).
