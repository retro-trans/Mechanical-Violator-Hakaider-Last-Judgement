# Mechanical Violator Hakaider — Last Judgement

English release 0.8.0 for Japanese Sega Saturn GS-9088 V1.001, 1996-11-08, disc 1 of 1. The 0.8.0 patch and target Track 1 are byte-identical to the tested 0.1.6 build.

## Play or patch

Open the CUE in work/output. The data and both audio tracks beside it are ready to test. Alternatively apply Hakaider-EN-0.8.0.xdelta with xdelta3 to an original raw Track 1, using a separate destination folder. Keep the original filenames and copy the original CUE and Tracks 2 and 3 into that folder. Never patch the CUE or audio tracks. The original files in the project root remain untouched. Avoid 0.1.0, which has a renderer bug.

SHA-256 values for the supplied files in track order followed by the CUE

    71beef1f9d643e1408173d5d50fc58e64fa1467227838fea76be850ab1eabc2d
    9e61257dd7f3ffdc748ec0cab16eb71e3a18e94a996e4a86c2060dd7bea165f3
    3f7611bfbdf44c289ce8e1cf98a7978933925e876540639cf6f0308309e55c25
    8056aea73190f5a869c7512b389f5337b213fdd5f3889f2b380dcca00bae28a9

The resulting Track 1 SHA-256 is 5742a825acc56ca84562355b30f42155c3bd881ade0edb8d80c3513a0857e9c9. Patch SHA-256 is 2154ec89494e845c9da503d2e7bf7c433e8afb57474116f4d33423834c87a74f.

## Edit the translation

Keep a single original Japanese BIN/CUE set in the repository root with the filenames shown in the README. Run the first two extraction commands below before editing. The Japanese files stay in the ignored work/source directory.

- Edit early.en.json, middle.en.json and late.en.json as ordered arrays of 320, 320 and 309 lines. The current renderer expects printable ASCII and permits 272 pixels in adventure dialogue and 248 in the gallery. Use menu.en.json for gallery and system strings.
- In movies0 through movies4, each cue holds a start time, an end time in seconds and the text. Use at most two lines. Edit terminal.en.json for the memory message and credits.en.json for staff cards.
- Graphics use tools/graphics.py, extra.py, poses.py and results.py. Run the graphics preview commands below to inspect local contact sheets.
- Run the movie commands once for a fresh checkout and whenever movies change. For a text-only edit after that, run build.py followed by audit.py. The build and audit rely on assertions, so keep Python optimizations off.

## Reproduce

Use Windows Python 3.11, Pillow, NumPy, PyAV, OpenCV and Arial Bold. Capstone 5 with SH support is only needed for disassembly. The optional play.ps1 example needs the local Ymir controller, BIOS and runner paths in that script. These are not bundled. Set XDELTA to the xdelta3 executable if it is not in work/emulator. From this folder run the following commands. Omit --write for a dry run before each write. The build replaces the test image for its configured version.

    py -3.11 tools/disc.py --write
    py -3.11 -X utf8 tools/extract.py --write
    py -3.11 tools/dg.py --write
    py -3.11 tools/preview.py --write
    py -3.11 tools/graphics.py --write
    py -3.11 tools/extra.py --write
    py -3.11 tools/poses.py --write
    py -3.11 tools/rank.py --write
    py -3.11 tools/results.py
    py -3.11 tools/cpk.py --all --write
    py -3.11 tools/credits.py --write
    py -3.11 tools/movie_audit.py --all --write
    py -3.11 tools/build.py --write
    py -3.11 tools/audit.py
    py -3.11 tools/inspect_line.py 4:11675
    .\tools\play.ps1 -Route boot

For optional native parity acceleration run `gcc -O3 -shared -o work/source/parity.dll tools/parity.c` before building. The Python fallback is slower. The reviewed English files under work/translation/en are sufficient for movie generation. Speech recognition is unnecessary. Font and library versions may affect rendered pixels and resulting hashes.

## Coverage and limits

- docs/disc.json lists all 1,019 ISO files with LBA, byte count and SHA-256. A raw Mode 1 sector carries 2,048 payload bytes starting at offset 16. The builder verifies original parity before modifying sectors and renews EDC and P/Q parity. It changed 121,366 sectors in 180 files. Re-extraction compared every file with the intended content or its original fingerprint. The xdelta round trip also compared all 568,516,032 bytes.
- docs/coverage.json maps 1,000 target records to 1,022 pointer slots, source hashes, English strings, widths and new offsets. This comprises 41 replay and storage strings in 3.BIN and 959 records in 4.BIN. The latter include 949 reviewed dialogue and narration rows, six status and storage strings, and four mixed-space records. The entries at 4:0f7c9, 4:133a8, 4:133bf and 4:133de are keyed separately to keep review indices stable. 4:0b19c is a 12-byte initialization structure copied at entry. Its apparent arrow is a false positive.
- See docs/early.md, middle.md and late.md for the 949-row review. The additional 51 entries were checked for meaning, wording and punctuation. The red and blue clue continues the open quotation at 785 and ends with Michael's signature. Gallery title 3:070d2 is interpretive. No inline variables were identified. Page commands and branch data are outside the strings and preserved. Original text bytes remain orphaned in the overlays. Scan references, not raw string counts.
- 156 DG2 files changed, including the 19 location signs within ADY.DG2, both sets of stage cards, tutorial prompts, nameplates, title, system warnings and save UI. Contact sheets are local in work/source. Graphics text is defined in tools/graphics.py and tools/extra.py. Existing English art stays where possible.
- The 20 edited movies include 184 spoken cues across 16 clips, three DEMO1 character names, the CG25 memory terminal, the KARI placeholder and two 17-card credit sequences. The total of 188 timed cues in docs/movies.json includes four silent labels. The terminal uses a separate frame range. See docs/movies0.md through movies3.md for the review and provisional staff readings.
- Seven annotated character graphics now carry short English action labels. The shooting results labels are stored separately in SPR/RES.BIN. The builder repacks them in place using tools/results.py. Movie screening used samples. Unseen routes and SPR/CHR*.BIN or BG/STG*.BIN may still contain embedded Japanese. HAK_ABS.TXT, HAK_BIB.TXT and HAK_CPY.TXT are original disc metadata and legal notices.
- Captions are permanent. A black band covers the bottom 28 pixels in spoken clips and 40 in DEMO1. Credits use redesigned cards with artwork from the disc. Repacking preserves movie file size, sample timestamps and audio, but changes internal packet locations and some keyframe flags. Cinepak palette substitutions may cause small image differences. Optical drive buffering, playback sync and decoder compatibility need real Saturn testing.
- The patch uses the existing low RAM font allocation and 14-pixel sprite height. It moves no file, changes no movie timing and expands no RAM or VRAM boundary. The game now reads variable-width lines precomposed at build time. New SH-2 code expands one packed byte into eight pixels per aligned VDP1 longword. Width limits are 272 pixels for adventure text and 248 for the gallery. Labels in textures use their own bounds. Actual hardware, all routes, gun calibration, cartridge RAM, late combat and endings remain unverified. VDP1 timing, palette appearance and unobserved calls to the modified renderer need hardware testing.
