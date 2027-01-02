# Afterform — Ember and Opal

[Signal Cult for VCV Rack](https://docs.signal-cult.works/) · [Ember](Afterform%20-%20Ember.vcv) · [Opal](Afterform%20-%20Opal.vcv)

Load either study with the band-limited Afterform prototype. Select your stereo output in **L + R**, start at a low volume and press **RUN**. Eight chords take just under 27 seconds at 72 BPM. Stop with RUN, then tap **RST** below it to rewind. The room continues to ring out. The sources run freely, so their phase can differ on the next pass.

**Ember** opens on D minor with an added ninth. Hearth uses Iron in the bass. Felt brings in a slowly slipping saw, Smoke captures two cycles of the third partial, and Glow adds a softer triangle through Hybrid. Listen for the changing balance between the two middle voices in the stereo field.

**Opal** starts with an open C add9 voicing without a third. Halo and Air sweep the number of cycles captured at B. Their harmonics move in steps while the notes stay put. Prism blends in a saw that slips against the reference. The longer, brighter Silver room carries those changes into the next chord.

## Ember Ghosts

[Open Ember Ghosts](Afterform%20-%20Ember%20Ghosts.vcv) in the prototype with the four ghost knobs. Use the Ember shortcuts below. The score and sources match Ember. Hearth, Smoke and Glow modulate all four ghost controls. Felt (Shift+7) leaves them unpatched for direct comparison. Start playback, wait eight seconds, then turn Felt's GHOST down to zero and back to 58%.

- **GHOST** blends the current wave with up to three past shapes. At 0% the original signal passes unchanged. The history fills even when the mix is dry. While it fills, unavailable shapes fade in as they arrive.
- **AGE** selects the first shape from 50 ms to 3 s ago. The other shapes are twice and three times as old.
- **DECAY** sets the half-life of the relative weights from 0 to 6 s. At zero only the first shape contributes. With AGE and DECAY both at one second, the weights are 4, 2 and 1.
- **DRIFT** moves the past shapes in phase against each other. At zero their phase origins align.

Drag the centre for the base and the ring for signed CV Influence. When GHOST is active the grey trace shows the historical wave and the bright trace shows the mix. FREEZE pauses history and phase drift. History starts fresh on reload. CYC A and CYC B still set the capture lengths.

The three shapes share the current oscillator pitch. Connect up to 16 pitch channels to 1V/OCT for separately band-limited playback of one evolving wave. The history and timbre controls are shared across channels. A, B and SUB remain dry.

Run `python pads.py --ghosts Ember` to regenerate the variation.

## Softer high notes

[Ember Soft](Afterform%20-%20Ember%20Soft.vcv) and [Ember Ghosts Soft](Afterform%20-%20Ember%20Ghosts%20Soft.vcv) use the same shortcuts and dependencies as their originals. Both soften a narrow tone that follows the chords around 1.6–2 kHz.

Jump to **Smoke** with Shift+8. Its B input captures two reference cycles of a source near the third harmonic. That puts a strong sixth harmonic in the table. The Soft versions start BLEND at 1.5% with +18% Influence. Increase the outer ring to bring the overtone back as the colour envelope rises. The original settings are 4% and +86%. The other three voices and the room keep their original settings.

Regenerate with `python pads.py --soft Ember` or `python pads.py --soft --ghosts Ember`.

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
