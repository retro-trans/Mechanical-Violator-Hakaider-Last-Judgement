# Spoken movie review for CG22–CG35

I reviewed all 13 FILM resources in the requested range. I listened through all 11 audio tracks using the source files and `tools/speech.py`, checked the recognition output against the voices and pauses, and inspected selected original frames for CG22 and CG25. CG30 and CG32 have no audio packets. There are no CG31, CG33 or CG34 CPKs on this disc.

| File | Cues | Review result |
| --- | ---: | --- |
| CG22 | 33 | Gil's defeat, Gurjev's revelation and Hakaider's refusal |
| CG23 | 13 | Gurjev's claim to divinity and admission of hatred |
| CG24 | 2 | The last repeated cry of hatred |
| CG25 | 4 | Two calls for Hakaider, his reply and his failed attempt at the terminal |
| CG26 | 0 | Electronic effects only |
| CG27 | 3 | Michael's broadcast and Hakaider's reply |
| CG28, CG29 | 0 | Engines and mechanical effects |
| CG30, CG32 | 0 | No audio |
| CG35_1, CG35_2, CG35_3 | 0 | Engines, action sounds and score |

## Accuracy

- CG22 at 27.39 restores the direct address to Gil. At 28.87–34.42 Gurjev explains that he built Gil as his double. I removed the recognition system's false timing across the long pause. The burst at about 40 seconds coincides with the blast and has no clear additional word. At 45.44 Gurjev addresses his son. At 50.51 Hakaider recognizes Gurjev. At 58.29–66.40 Gurjev describes cutting open his own head and transplanting his brain.
- CG22 at 91.72 uses imagination for the middle faculty. The spoken Japanese could also mean creativity. At 107.65 I took the claim of perfection to include both beings because Gurjev has just called them both gods.
- CG23 at 38.47 is a threat of revenge. CG24 at 4.34 and 5.73 repeats hatred, with the target explicit in the second cry. The recognition results misidentified both passages.
- CG25 had an empty recognition file. I recovered all four utterances by ear. The last at 45.50 is terse and leaves the failed action unspecified. The picture shows Hakaider lowering his head after using the terminal.
- CG26 has no spoken sign-off. CG27 at 7.02 is Hakaider responding to the challenge. His recognition of Michael is a separate cue.

## Editorial review and proofreading

I reviewed all 55 cues for timing and voice. CG22 at 100.56 uses a shorter transition to keep reading speed at or below 16 characters per second. The two refusals echo each other. CG23 at 36.02 keeps the change from controlled speech to rage. CG25 at 45.50 avoids a casual tag question. CG27 follows the corresponding late adventure dialogue at indices 801–803.

I checked the 55 final cues for names, punctuation, timing order, duration and wrapping. The longest line has 34 characters and the widest measures 201 pixels in Arial Bold at 12 pixels. No cue exceeds two lines. A dry run of `py -3.11 tools/cpk.py CG22 CG23 CG24 CG25 CG27` reached every cue and fit all five original file sizes. This test covers offline packing only. It does not verify Saturn playback.
