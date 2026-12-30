# Hot Cathode — Twin Sweep

[Signal Cult for VCV Rack](https://docs.signal-cult.works/)

Open the patch with the Signal Cult development build containing Hot Cathode.
Select a stereo device in Audio 2 for the portable version. Start with a low
monitor level. Press RUN once to open the two output VCAs and restart the
11-second sweep. Press RST to restart the modulation. Press RUN again to mute.
The oscillator runs freely. Shift+1 jumps to transport and Shift+6 to Twin sweep.

Sin / Tri feeds a sine to the left triode and a triangle to the right.
Drive 11s sweeps the input gain through the green cable. Reduce Influence
on the DRIVE ring to zero to hold the gain steady. Compare 12 and 24 V
SUPPLY at matched output levels. Unplug IN R for a dual mono comparison.

Use `python demo.py PATH_TO_PLUGIN_CHECKOUT` to build the device-neutral
and personal versions under `build/hot-cathode`. Share only the portable copy.

## Dependencies

- [Signal Cult](https://docs.signal-cult.works/audio/) development build
- [VCV Free](https://library.vcvrack.com/Fundamental) for Pulses, Unity, LFO, VCA-2 and VCO
- [Audio 2](https://library.vcvrack.com/Core/AudioInterface2)
- [MindMeld PatchMaster](https://library.vcvrack.com/MindMeldModular/PatchMaster)
- [Stoermelder GLUE](https://library.vcvrack.com/Stoermelder-P1/Glue) and [GOTO](https://library.vcvrack.com/Stoermelder-P1/Goto)
- [Inklen Cable Colour Key](https://library.vcvrack.com/Inklen-CableColourKey/CableColourKey)
