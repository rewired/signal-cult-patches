# Afterform — Molt

[Signal Cult for VCV Rack](https://docs.signal-cult.works/) · [Open Molt](Afterform%20-%20Molt.vcv) · [Original study](skin-and-bone.md)

Use the Afterform prototype. Select stereo outputs in **L + R**, start at a low volume and press **RUN** in MOLT. Stop with the same button and tap **RST** to rewind Drift. The free-running source oscillators keep their phase and the spring can ring out.

| Shortcut | Destination |
| --- | --- |
| Shift+1 | MOLT transport |
| Shift+2 | Broken pulse, 116 BPM |
| Shift+3 | Wire crack and drum voices |
| Shift+4 | Break bus |
| Shift+6 | Skin, moving seam |
| Shift+7 | Bone, drum memory |
| Shift+8 | Steel chamber |
| Shift+9 | Stereo sums |
| Shift+0 | Seam sweep |

**Skin** uses the square output of Reference to clock both capture channels. One captures the matching sine, the other captures Slip saw, just over an octave higher. Watch its discontinuities drift across the window. Seam sweep opens BLEND while increasing CYC B from one to five periods and reducing TENSION and DIFFUSE. Bass hold shapes the volume separately. The snare hits EXCITE.

**Bone** records Break bus into A between consecutive sixteenth-note triggers from track 6. The bass audio goes into B, clocked by its own EOC. In ACCUMULATE, each new frame blends with the stored wave. Track 8 triggers Ink swell in a five-step pattern at two steps per beat. The swell brings the drum imprint forward, reduces TENSION and shortens the memory. Seven velocity values on track 6 change DRIVE and RETURN independently of that swell.

**Adjust the attack.** Jump to Skin with Shift+6 or Bone with Shift+7. Drag the centre of IMPACT in the right knob bank to change the force of EXCITE and STRIKE. Skin starts at 8% and Bone at 5%. At 0% no new impulse is added. Existing motion decays. Bone still captures the drum bus through A and the dry drums still play. Patch a CV into the socket beside IMPACT and drag the outer ring to set signed modulation depth.

**Try it.** Turn down channels 1 and 4 on both sums to silence the direct drums and spring. Leave Break bus up so it still feeds Bone. Unplug both yellow pitch cables. Listen to the moving harmonics on fixed pitches. Toggle FREEZE on each voice in turn, then release it. Reload without saving to restore the full arrangement.

Requires Signal Cult with Afterform, Drift, DV Kick, DV Snare, DV Hats and Tension, Rack Core Audio 2, [VCO](https://library.vcvrack.com/Fundamental/VCO), [ADSR](https://library.vcvrack.com/Fundamental/ADSR), [VCA-2](https://library.vcvrack.com/Fundamental/VCA), [VCA Mix](https://library.vcvrack.com/Fundamental/VCMixer), [PatchMaster](https://library.vcvrack.com/MindMeldModular/PatchMaster), [Inklen Cable Colour Key](https://library.vcvrack.com/Inklen-CableColourKey/CableColourKey), [GLUE](https://library.vcvrack.com/Stoermelder-P1/Glue) and [GOTO](https://library.vcvrack.com/Stoermelder-P1/Goto).

## Molt Magnetic

[Open Molt Magnetic](Afterform%20-%20Molt%20Magnetic.vcv) with the Afterform prototype that includes **DRIVE MODEL** beside **RECORDING**. The shortcuts and dependencies above also apply here. Skin (Shift+6) starts on Tape with 8% IMPACT. Bone (Shift+7) starts on Hybrid with 5% IMPACT.

The model shapes the wave as it is written, before the spring responds. Try switching Bone between Original and Hybrid while the drums play. Watch OUT as the accents change. Set effective DRIVE to zero to bypass the shaping. If CV is connected, set its Influence to zero for this check. Changes crossfade over 16 ms. Release FREEZE to hear changes to a frozen wave.

| Model | What changes |
| --- | --- |
| Original | Retains the first prototype's saturation and is the default for older patches. |
| Tape | Each point in the wave retains a magnetic history. Raise MEMORY to slow the response. |
| Iron | A transformer core model shapes the wave according to magnetic flux and loss. |
| WDF | A wave digital filter models diode clipping. |
| WDF + ADAA | Reduces aliasing at the diode stage. High pitches can still alias during playback. |
| Hybrid | Runs Tape, Iron and WDF + ADAA in sequence. |

Run `python molt.py` beside the original Skin and Bone patch to regenerate Molt or `python molt.py --magnetic` for Molt Magnetic. An optional output path outside the repository creates a fresh personal copy.
