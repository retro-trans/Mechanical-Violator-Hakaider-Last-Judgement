# 0.1.1 debug and replay notes

Use tools/play.ps1 from the project root. It runs the local silent headless Ymir with the Japanese 1.01 IPL. The skill helper uses process stdio, so no network port or shared emulator settings are needed. End only that session with quit. Pass -Route boot, title, menu or newgame. The default newgame route reaches frame 2125. All inputs in docs/newgame.txt are ordinary controller steps. Use a new output directory for each run. The full evidence is in work/ui/en2/session.jsonl, PNGs and route segments. en1 is the superseded 0.1.0 test.

## Reproducing 0.1.1

1. From the newgame endpoint, save en011_skip. Step 150 for Assault and another 285 for the rail shooter. No stage clear is implied.
2. For a debug preview only, load en011_skip and run the commands below individually. Check for a master breakpoint at 0600477E, originally 060587A0 at 06058868 and 01 at 0603EDC8. Abort the preview if these differ. A read of 06058908 must return the pointer 060588D8. This borrows the adventure overlay instead of the first combat overlay at the normal loading boundary. Never switch overlays in a live menu. Prior tasks can retain stale code pointers.

       debug until 0600477e 150
       debug read 06058868 4
       debug read 06058908 4
       debug read 0603edc8 1
       debug write 0603edc8 02
       debug write 06058868 060588d8
       step 150
       debug write 06058868 060587a0
       step 200
       tap Start
       step 300

3. At the empty System RAM save screen, tap A, step 360, tap A, step 70. Save en011_dialogue. Tap A then step 65 to see 4:11675 and 4:11686. PNG 0014 confirms both lines. To preview 4:1195c on this same page, load en011_dialogue, confirm debug read 0606c6d8 8 returns 20225A1F20225B38, then debug write 0606c6d8 20226f95, tap A, step 65. PNG 0017 confirms the 272-pixel line fits. Restore en011_dialogue and recheck those eight bytes. Never save story progress from injected dialogue.
4. The full work/ui/en2/route-004.txt starts at en011_dialogue. It reaches the Trash Can, Turquoise and Ruby, holds A+B+C+Start for 12 frames, returns to title, loads Data 1 and advances to a street junction. This verifies an ordinary in-game save and soft-reset load on the debug-assisted route. The checkpoint en011_ruby is before reset. en011_fork is the junction at frame 9414. Left then Up reaches Candle, Right faces Hard & Dead. Up at the bar returns CLOSED. See PNGs 0030, 0041, 0046, 0053, 0111, 0114 and 0115. All four en011 checkpoints live with this run. No original hardware, full progression, alternate ending, cartridge save or light gun test was performed.

## Inspect and trace

- py -3.11 tools/inspect_line.py "take a look" finds matching IDs. Give an ID instead to verify actual rebuilt bytes, width and pointer values. py -3.11 tools/sh.py 4 9fc0+146 disassembles the original overlay. py -3.11 tools/audit.py compares expected pixels, pointers and all non-renderer overlay bytes, including page controls.
- 060045DA dispatches the overlay via selector 06023C12. 06004754 loads ordinary overlays and 0600477E loads numbered combat files. 0605B000 is their shared base. 0603EDCA is the adventure state, 0603EDD4 holds task flags. Adventure pages use 12-byte entries, a command word then text pointers at +4 and +8. 0605DB70 and 0605DB82 call the renderer at 06064FC0 with R4 as line pointer and R5 as sprite slot 8 or 9. The gallery renderer is at 06061980. SH-2 R15 is the stack and PR is the return address.
- KANJI1.DAT occupies 429828 bytes at 20200000. The expansion table uses the first 1024 bytes and packed lines end at offset 259218 exclusive. The entry format is one width byte in units of 8 followed by 14 rows of 1-bit pixels. Each set bit becomes index 15. Width computation uses Arial Bold advances. The engine allocates aligned sprites at 0600D406 and returns addresses via 0600D570. 0605348C points to ten-byte sprite descriptors. Do not write live VRAM or hot reload code. Checkpoints are build-specific. Native frame input and framebuffer PNGs replace controller hooks. Thread-safe code replacement and a standalone state parser are not implemented.
- 0.1.0 showed a damaged first line after advancing from 4:11670. A write watch at 25C73700 revealed the second line continued past its sprite. In 0.1.1 the branch at renderer +9E reaches +132, skipping the old glyph loop. Only the corrected build is suitable for testing.

## Movie playback

Launch muted headless Ymir with `.\tools\play.ps1 -Folder work/output -Route menu -Out movieCheck`. At frame 1765 use these commands individually.

    tap A
    debug until 0605fb64 280
    debug read 0606fdb4 14
    save film014
    step 460

The read at 1917 should return 50524F4C4F472E43504B00000000 (PROLOG.CPK). The shot at 2377 in work/ui/en014 is normal New Game playback. For a temporary 240 x 180 preview, advance to CG01 as follows.

    load film014
    step 400
    tap Start
    debug until 0605fb64 500
    save cg014
    debug read 0606fdc2 14

At frame 2395 confirm 434730312E43504B000000000000 (CG01.CPK) before substituting CG25 in this emulator session.

    debug write 0606fdc2 434732352e43504b00
    step 1950
    step 25
    step 25
    load cg014
    debug read 0606fdc2 14
    quit

See en014/0011-frame-4345.png and 0012-frame-4370.png for the terminal. The following shot restores the full scene above the subtitle band. The earlier experimental frames 3897 to 3957 were distorted by substituting a smaller clip into the 320 x 224 prologue slot. Always match the movie dimensions. The 0.1.2 STAFF preview at work/ui/en012/0012-frame-2897.png used 53544146462e43504b00 and 980 frames from the corresponding checkpoint. No filename override ships in the patch. Never share checkpoints across versions.

Movie layouts are in work/ui/movies.json. Within the last strip, subtitle redraws borrow 16 low-use V4 entries, redirect any affected artwork to nearby colors and restore the original table on the next predictive frame. The credit movies use new stills. Internal offsets and compressed packet sizes change. Original file lengths, sector locations, dimensions, clock and audio are checked offline. Verify decoder load, buffering and lip sync on a physical Saturn.

## 0.1.6 combat results

Use tools/play.ps1 with -Route ../work/playtests/Hakaider-20261230-1023/baseline and a new -Out name for a cold controller replay to Assault at frame 8998. The archived verify/session.jsonl records the separate life-assisted route. No assisted behavior is in the build. Use the --load option of the Ymir controller and the corresponding verify/results.ymh with the 0.1.6 image to review the corrected screen directly.

The shared result screen uses SPR/RES.BIN, separate from the ranking screen. The CHR.CHS directory has a count at 16 and offsets from 16. Entries 1, 2 and 3 start at file offsets 1316, 2143 and 2884. They are 827, 741 and 701 bytes including two bytes of dimensions. tools/results.py preserves every offset and compresses each 96 x 24 image to the exact original space. The 4-bit palette uses 0 transparent, 14 black and 15 white. The original and translated images were checked against captured VDP1 sprite bytes in the respective result checkpoints. Real hardware timing is still unverified.
