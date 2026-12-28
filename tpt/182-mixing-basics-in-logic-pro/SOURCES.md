# SOURCES: Mixing Basics (182)

Logic Pro features named in this kit were checked against Apple's Logic Pro User Guide (support.apple.com/guide/logicpro). No Apple logos or screenshots are used; "Logic Pro" is a compatibility word only.

| Feature used | Guide page checked |
|---|---|
| Compressor: Threshold, Ratio, Attack, Release, Knee, gain reduction meter; 4:1 means 4 dB in gives 1 dB out above the threshold | "Use Compressor" / "Compressor main parameters" |
| ChromaVerb: room types, Main view (Attack, Size, Density, Distance, Decay), Details view | "ChromaVerb overview" |
| Level Meter modes (Peak, RMS, True Peak) and Loudness Meter (LUFS) | "Level and loudness meters", "Loudness Meter" |
| Pan knob on mono strips, Balance on stereo strips, Option-click returns to center | "Set channel strip pan or balance positions", "Channel strip controls" |
| Channel EQ added from the EQ display area of a strip | "Use the Channel EQ" |
| Send slot routes to a bus, aux channel strip, Send Level knob | "Channel strip controls" |
| Cycle area, File > Bounce > Project or Section, Include Audio Tail, automation key A | as for tpt/148 SOURCES.md |

## Not confirmed (written generically or hedged "if your version has it")
- Channel EQ Analyzer button and high-pass filter details
- Compressor "Dynamics" plug-in group name and the output gain control name
- Mixer key command (X)
- Automatic aux creation when choosing a Bus
- ChromaVerb dry/wet controls (the kit says only to set the amount with the send knob)

QA: confirm these on a Mac with current Logic Pro.

Numbers: compressor and frequency-map figures are computed in gen.py and re-checked by hand-typed values in `gen.py --check`. Ranges (headroom -6 to -3 dBFS, "a few dB") are starting points, not rules.
