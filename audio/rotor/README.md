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

## Slip Current

Append `--slip` to the generator command for a second interpretation of the same eight bars. RUN and RST work as above. Listen through a full loop. The bass motor advances the optical pickup and sets the timing of the bright accents, so their position depends on the path through the harmony.

| Shortcut | What to listen for |
|---|---|
| Shift+1 | RUN starts all four banks. RST re-aligns shafts and clock. |
| Shift+2 | Close voicings keep a common chord reference across the stereo field. |
| Shift+3 | The three rows set brake pressure, inertia and reverse direction. |
| Shift+6 | Brake drum uses a two-period dynamo with four optical bars. The last eighth applies a hard brake. Adding inertia on earlier steps briefly pulls the pitch down. |
| Shift+7 | Freewheel disconnects for the last 32% of each bar. Its left-hand chord drifts below the right-hand reference. The bass shaft phase moves its receiver. |
| Shift+8 | Backspin uses brush impulses on eighths 2, 5 and 7. The last two push in reverse. ENERGY opens its level in both mixers. Its signed RPM changes the right chord pulse width. |
| Shift+9 | Compare the left and right balances. The right motor blends in a fifth (12 bars against 8 magnetic periods) according to the energy of the coasting chord. |

To hear the mechanical timing, watch the **128 rev** envelope. The bass INDEX fires it every 128 shaft turns and briefly favors the optical octave on Backspin. Reduce BRAKE Influence on Brake drum to zero, restart and compare where those accents fall.
