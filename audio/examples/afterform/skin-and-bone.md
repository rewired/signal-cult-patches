# Afterform — Skin & Bone

[Signal Cult for VCV Rack](https://docs.signal-cult.works/) · [Open the patch](Afterform%20-%20Skin%20and%20Bone.vcv)

Load the Afterform prototype, choose a stereo device in **L + R** and start with the listening level low. Press **RUN** in **SKIN**. Listen for the glassy note that answers the bass on the first snare hit. Stop with RUN and tap **RST** below it to rewind Drift. The spring tail can ring out after stopping.

| Shortcut | Destination |
| --- | --- |
| Shift+1 | SKIN transport |
| Shift+2 | Broken pulse, the eight-track score |
| Shift+3 | Wire crack and the other drum voices |
| Shift+4 | Break bus |
| Shift+6 | Skin, the struck bass |
| Shift+7 | Bone, the glass reply |
| Shift+8 | Steel chamber |
| Shift+9 | Left sum and Right sum |

**Skin** reads one saw period and two sine periods using each oscillator's square wave for sync. Audio from **Wire crack** also strikes the bass through EXCITE. **Bone** captures the bass before the volume envelope. The bass EOC pulses mark its cycle boundaries at SYNC B. ACCUMULATE blends successive cycles. Three sine periods in A give the reply its bright upper partial. The snare gate excites this voice even when the bass envelope is closed.

**Broken pulse** runs at 116 BPM. Tracks 1–3 play kick, snare and closed hats. Tracks 4 and 5 play bass and reply. Track 6 sends seven repeating velocity values to BLEND on Skin and DIFFUSE on Bone. Each 64-step phrase shifts that pattern by one position. Track 7 opens the hats. Track 8 briefly freezes Bone.

1. At Shift+7 turn CYC A from 3 to 1. Listen to the high chime drop. Restore 3 and hold the shape with FREEZE. The pitches still change.
2. At Shift+6 raise RETURN for a shorter rebound, then lower it and turn MEMORY up. Watch the lower trace after each snare.
3. At Shift+9 lower channel 1 on both sums to hear the snare shaping the synth without the dry drums. Channels 2, 3 and 4 carry bass, reply and spring return.

Requires Signal Cult with Afterform, Drift, DV Kick, DV Snare, DV Hats and Tension, Rack Core Audio 2, [VCO](https://library.vcvrack.com/Fundamental/VCO), [ADSR](https://library.vcvrack.com/Fundamental/ADSR), [VCA-2](https://library.vcvrack.com/Fundamental/VCA), [VCA Mix](https://library.vcvrack.com/Fundamental/VCMixer), [PatchMaster](https://library.vcvrack.com/MindMeldModular/PatchMaster), [Inklen Cable Colour Key](https://library.vcvrack.com/Inklen-CableColourKey/CableColourKey), [GLUE](https://library.vcvrack.com/Stoermelder-P1/Glue) and [GOTO](https://library.vcvrack.com/Stoermelder-P1/Goto).

Run `python skin_and_bone.py` to regenerate the neutral file. An optional output path outside the repository creates a new personal copy for the Steinberg UR816C.
