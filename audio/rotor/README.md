# Still Current

[Signal Cult for VCV Rack](https://docs.signal-cult.works/)

An eight-bar loop in D minor at 94 BPM. Four instances of rotor supply all the audio. Use a Signal Cult build that includes rotor. In the portable patch select an output device on Audio 2. Start at low volume. Press RUN to start, tap RST to return to the opening chord, then switch RUN off to silence the patch.

| Bar | Harmony including the reply | Bass | Reply pitch class |
|---|---|---|---|
| 1 | Dm9 | D2 | E |
| 2 | B♭maj7 | B♭1 | F |
| 3 | Fmaj7/A | A1 | C |
| 4 | Cadd9/G | G1 | D |
| 5 | Gm9 | G1 | A |
| 6 | B♭maj9 | B♭1 | C |
| 7 | Em7♭5 | E2 | B♭ |
| 8 | A7♭9 | A1 | G |

Listen for the D dropping to C♯ above the held G and B♭ in the last two bars. The resolution comes on the next pass. The two three-voice pads sit four cents either side of concert pitch. Their optical widths move in opposite directions. To hear the optical pickup more clearly, raise BLEND on Velvet left and Velvet right together.

| Shortcut | Destination |
|---|---|
| Shift+1 | RUN and RST |
| Shift+2 | Close voicings |
| Shift+3 | Afterbeat |
| Shift+6 | Low pulse |
| Shift+7 | Velvet left |
| Shift+8 | Glass reply |
| Shift+9 | Left mix |

Run `python demo.py <plugin-root> <output-directory>` to generate portable and personal copies. Only distribute the portable copy.

## Required modules

- [Signal Cult](https://library.vcvrack.com/SignalCult) with rotor from the local development build
- [Audio 2](https://library.vcvrack.com/Core/AudioInterface2), [Clocked](https://library.vcvrack.com/ImpromptuModular/Clocked), [PatchMaster](https://library.vcvrack.com/MindMeldModular/PatchMaster)
- [Pulses](https://library.vcvrack.com/Fundamental/Pulses), [Unity](https://library.vcvrack.com/Fundamental/Unity), [SEQ-3](https://library.vcvrack.com/Fundamental/SEQ3), [Merge](https://library.vcvrack.com/Fundamental/Merge), [ADSR](https://library.vcvrack.com/Fundamental/ADSR)
- [Sum](https://library.vcvrack.com/Fundamental/Sum), [VC Mixer](https://library.vcvrack.com/Fundamental/VCMixer), [VCA](https://library.vcvrack.com/Fundamental/VCA)
- [Glue](https://library.vcvrack.com/Stoermelder-P1/Glue), [Goto](https://library.vcvrack.com/Stoermelder-P1/Goto), [Cable Colour Key](https://library.vcvrack.com/Inklen-CableColourKey/CableColourKey)
