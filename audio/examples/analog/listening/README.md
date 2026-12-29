# Listening Lab

[Signal Cult for VCV Rack](https://docs.signal-cult.works/) · [Ember Relay](../README.md)

Open one station in the combined development build with the seven Analog modules.
Select your device on Audio 2 for a portable copy. Press **RUN** in LAB and let the
six notes repeat once. The last pause is a good time to press **B**. Dark means A,
lit means B. Press again to return to A. Only the listed parameter is mapped.
Try the extra control after comparing both states. Stop with RUN and tap RST to rewind.

**Shift+1** centers LAB. **Shift+6** centers the instrument or processor.
Each station plays one mono signal on both output channels. Expect different
average levels when a filter removes bass or an envelope holds notes longer.

| Station | A → B | What to listen for | Try next |
| --- | --- | --- | --- |
| [01 Corrosion](01%20-%20Corrosion.vcv) | MIX dry → clipped | Compare the edge of the attack with the quieter tail. | Lower FILTER in B. |
| [02 Feral](02%20-%20Feral.vcv) | LP PK 10% → 76% | Listen for ringing at the same frequency across different pitches. | Sweep LP FREQ slowly. |
| [03 Morph](03%20-%20Morph.vcv) | MORPH low-pass → band-pass | Follow the fundamental as the low end falls away. | Move FREQ with B lit. |
| [04 Afterglow](04%20-%20Afterglow.vcv) | MIX dry → compressed | Compare the first attack after the pause with the two close notes at the end. | Lower REDUCE. |
| [05 Venom](05%20-%20Venom.vcv) | ENV 0 → +3.8 octaves | Hear the filter open and close on each note of the internal voice. | Lengthen DECAY. |
| [06 Articulation](06%20-%20Articulation.vcv) | DECAY 55 → 510 ms | ENV controls the volume of Test saw through Note amp. Listen to the gaps. | Change the saw to a triangle. |
| [07 Extract](07%20-%20Extract.vcv) | REL 18 → 310 ms | A saw pluck feeds the detector. Only a sine controlled by its ENV reaches the output. | Raise ATTACK to soften the leading edge. |

## Required modules

Use the local Signal Cult development build for Drift and the featured module.
The other dependencies are [Audio 2](https://library.vcvrack.com/Core/AudioInterface2),
[VCO](https://library.vcvrack.com/Fundamental/VCO),
[ADSR EG](https://library.vcvrack.com/Fundamental/ADSR),
[VCA Mix](https://library.vcvrack.com/Fundamental/VCMixer),
[PatchMaster](https://library.vcvrack.com/MindMeldModular/PatchMaster),
[GLUE](https://library.vcvrack.com/Stoermelder-P1/Glue),
[GOTO](https://library.vcvrack.com/Stoermelder-P1/Goto) and
[Inklen Cable Colour Key](https://library.vcvrack.com/Inklen-CableColourKey/CableColourKey).

Run `python lab.py` to rebuild portable patches. Use `--personal PATH` for a new
UR816C folder outside the repository. Existing personal folders are protected.
