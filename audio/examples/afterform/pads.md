# Afterform — Ember and Opal

[Signal Cult for VCV Rack](https://docs.signal-cult.works/) · [Ember](Afterform%20-%20Ember.vcv) · [Opal](Afterform%20-%20Opal.vcv)

Load either study with the band-limited Afterform prototype. Select your stereo output in **L + R**, start at a low volume and press **RUN**. Eight chords take just under 27 seconds at 72 BPM. Stop with RUN, then tap **RST** below it to rewind. The room continues to ring out. The sources run freely, so their phase can differ on the next pass.

**Ember** opens on D minor with an added ninth. Hearth uses Iron in the bass. Felt brings in a slowly slipping saw, Smoke captures two cycles of the third partial, and Glow adds a softer triangle through Hybrid. Listen for the changing balance between the two middle voices in the stereo field.

**Opal** starts with an open C add9 voicing without a third. Halo and Air sweep the number of cycles captured at B. Their harmonics move in steps while the notes stay put. Prism blends in a saw that slips against the reference. The longer, brighter Silver room carries those changes into the next chord.

## Listen inside a chord

1. Jump to Drift with Shift+2. Set LENGTH to 1 on tracks 1–4 and leave 5–8 running. Rewind and start. The same voicing now returns on every bar.
2. Jump to Felt or Halo with Shift+7. The **colour** envelope at the left changes BLEND, TENSION and DIFFUSE. The next voice's colour envelope changes DRIVE, MEMORY, RETURN and PHASE. A third envelope adds slight pitch drift through FM. The **swell** at the right only controls volume.
3. Toggle FREEZE. Listen for the wave to settle while the level and pitch still move. Release FREEZE and watch OUT change shape again. In Opal, watch CYC B as well. Reduce the outer Influence ring on CYC B to zero to hold the capture length steady.
4. For a dry comparison, turn MIX down in the room at Shift+0. Reload without saving to restore the arrangement.

Drift tracks 1–4 carry the four notes and their gates. Tracks 5–8 drive colour envelopes every five, seven, three and six beats. The different periods shift the timbre across repeats. IMPACT starts at zero throughout. The square output of Cycle clock synchronizes both captures on all four voices.

| Shortcut | Ember | Opal |
| --- | --- | --- |
| Shift+1 | RUN and RST | RUN and RST |
| Shift+2 | Chords and colour gates | Chords and colour gates |
| Shift+3 | Cycle clock and sources | Cycle clock and sources |
| Shift+4 | Stereo sums | Stereo sums |
| Shift+6 | Hearth | Pearl |
| Shift+7 | Felt | Halo |
| Shift+8 | Smoke | Prism |
| Shift+9 | Glow | Air |
| Shift+0 | Copper room | Silver room |

Requires the local Signal Cult prototype with Afterform, Drift and Tension, Rack Core Audio 2, [VCO](https://library.vcvrack.com/Fundamental/VCO), [ADSR](https://library.vcvrack.com/Fundamental/ADSR), [VCA-2](https://library.vcvrack.com/Fundamental/VCA), [VCA Mix](https://library.vcvrack.com/Fundamental/VCMixer), [PatchMaster](https://library.vcvrack.com/MindMeldModular/PatchMaster), [Inklen Cable Colour Key](https://library.vcvrack.com/Inklen-CableColourKey/CableColourKey), [GLUE](https://library.vcvrack.com/Stoermelder-P1/Glue) and [GOTO](https://library.vcvrack.com/Stoermelder-P1/Goto).

Run `python pads.py Ember` or `python pads.py Opal` next to Molt Magnetic to rebuild the device-neutral patches. An optional output path outside the repository creates a fresh personal copy.
