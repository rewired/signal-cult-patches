# Afterform — Elastic Fifth

[Signal Cult for VCV Rack](https://docs.signal-cult.works/) · [Open the example](Afterform%20-%20Elastic%20Fifth.vcv)

Use the Signal Cult prototype containing **Afterform**. A matching version number alone does not guarantee that the module is present. Select a stereo device in **L + R**, turn the listening level down and press **RUN**. The first note and its fifth alternate at 120 BPM. Stop with RUN and tap **RST** below it to rewind.

| Shortcut | Destination |
| --- | --- |
| Shift+1 | RUN and RST |
| Shift+2 | Four steps at 120 BPM |
| Shift+3 | Saw cycle |
| Shift+6 | Elastic voice |

**Saw cycle** feeds a saw into IN A and its square into SYNC A. **Sine pair** feeds a sine and its own square into B. The two rising edges that bound A enclose one period. B uses two periods. The white markers show the ends of each window. The lower trace shows the playable wave, with its recent shape in grey. **First hit** combines the RUN pulse with the sequence gates. Each hit excites the wave and fires **Short notes**, which opens **Level** and moves BLEND toward B.

1. Jump to **Elastic voice**. Set SYNC PERIODS B to 1. Watch the two humps become one and listen to the octave change in the B component. The yellow pitch cable still sets the playback rate.
2. Select CAPTURE under RECORDING. Change CYC B back to 2. Press CAPTURE to replace the stored sources at their next window boundaries. STRIKE disturbs the shape. FREEZE holds it while pitch continues to follow the sequence.
3. Release FREEZE and select ACCUMULATE. Raise MEMORY. Move the saw's pitch with SYNC A disconnected from its original source and patched to the other square instead. Successive captures now blend together. Restore both square connections for stable windows.
4. Drag the middle of BLEND vertically to change the starting mix. Drag the outer ring below zero to reverse the envelope's effect. Use the context menu to move either bank of CV sockets.

The two capture inputs use channel one. With no sync cable, a rising crossing near zero starts each period. Complex signals may produce several crossings. The input buffer accepts 4–131072 samples per window (up to 2.73 s at 48 kHz). The oscillator resamples each window into 256 points. High notes and discontinuities can alias in this prototype.

Requires Rack Core Audio 2, VCV Free [VCO](https://library.vcvrack.com/Fundamental/VCO), [Pulses](https://library.vcvrack.com/Fundamental/Pulses), [SEQ 3](https://library.vcvrack.com/Fundamental/SEQ3), [Unity](https://library.vcvrack.com/Fundamental/Unity) (legacy, loaded by the patch), [ADSR](https://library.vcvrack.com/Fundamental/ADSR), [VCA-2](https://library.vcvrack.com/Fundamental/VCA), [PatchMaster](https://library.vcvrack.com/MindMeldModular/PatchMaster), [Inklen Cable Colour Key](https://library.vcvrack.com/Inklen-CableColourKey/CableColourKey), [GLUE](https://library.vcvrack.com/Stoermelder-P1/Glue) and [GOTO](https://library.vcvrack.com/Stoermelder-P1/Goto).
