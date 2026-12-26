# GarageBand

> [!NOTE]
> Neither Novation PDF mentions GarageBand. The first section follows from the PDFs. The second combines a search summary of [Novation's setup article](https://support.novationmusic.com/hc/en-gb/articles/23929526371346-Launchkey-MK4-GarageBand-for-Mac-Setup), which could not be opened directly, with a check on a Launchkey MK4 49 and GarageBand 10.4.15. The [control chart](#control-chart) comes entirely from hardware tests.

## What works without any script

The Launchkey is a standard USB MIDI keyboard, so anything it sends as ordinary MIDI can play a GarageBand instrument:

- Keys, pitch wheel, modulation wheel and sustain pedal
- [Scale mode](../play/scales.md), [chord modes](../play/chords.md) and the [arpeggiator](../play/arpeggiator.md), which all run on the keyboard itself
- Pads in Drum mode, which send notes C1 to D♯2
- [Custom Modes](../play/control-modes.md#custom-modes)

By default these use different MIDI channels: keys on 1, chord modes on 3 and drums on 10. If your software treats channels separately, change them in the [Settings menu](../hardware/settings.md).

The DAW-only modes (Plugin, Mixer, Sends and Transport on the encoders, DAW on the pads, Volume on the faders) stay unavailable until software puts the keyboard into [DAW mode](../midi/daw-mode.md).

<sub>Source: UG p. 21–25, 28–49, 51; PRG p. 5–8</sub>

## Deeper control with Novation's script

GarageBand for Mac uses the same script package as Logic Pro. The steps in Novation's article, according to the search summary:

1. Update the firmware in Components.
2. Quit GarageBand.
3. Run Novation's installer, **Novation Launchkey MK4 Logic Controller Scripts**.
4. Connect the Launchkey, open GarageBand and accept the **Auto Assign** prompt if it appears.

This also prepares Logic Pro. See [Use it with both](logic-pro.md#use-it-with-both-logic-pro-and-garageband).

### Check that GarageBand found it

Open **GarageBand > Settings > Audio/MIDI**. **MIDI Controller** should read **Focusrite - Novation Launchkey MK4** followed by your model's size. If it does not, choose it from that menu.

This was confirmed with script version 3.0.0 and GarageBand 10.4.15.

With a project open, the Launchkey's screen shows "GarageBand".

## Control chart

Novation publishes no control list for GarageBand that we could open, so this one comes from testing: a Launchkey MK4 49 with script 3.0.0, GarageBand 10.4.15 and a project with nine software instrument tracks. Where a row covers controls 1–8, a few of them were tried and the rest follow the same pattern. Other versions may behave differently.

The **encoders** are the eight round knobs above the pads.

### Encoders (knobs)

Hold **Shift** and press a pad in the top row to choose the mode. The encoders act at once from the current value, without pickup.

| Mode | Encoder | In GarageBand |
|---|---|---|
| **Plugin** (Shift + pad 1) | 1–8 | The selected track's Smart Controls, left to right and top row first. On *Classic Electric Piano*: Bell, Treble, Tremolo, Ambience, Drive, Bass, Chorus, Reverb |
| **Mixer** (Shift + pad 2), page 1 | 1–8 | Volume of tracks 1–8 |
| **Mixer**, page 2 (**Encoder ▼**) | 1–8 | Pan of tracks 1–8 |
| **Mixer**, page 3 (**Encoder ▼** again) | 1–8 | Opens the Channel EQ window for the selected track. The individual encoders were not mapped; [Logic Pro's EQ page](../daw/logic-pro.md#mixer-mode-eq) is the likely layout |
| **Sends** (Shift + pad 3) | 1 | No visible effect. Encoders 2–8 not tested |
| **Transport** (Shift + pad 4) | 1 | Moves the playhead |
| | 2 | Zooms the timeline. Clockwise zooms in |
| | 3 | Moves the start of the cycle (loop) area |
| | 4 | Moves the end of the cycle area |
| | 5 | No visible effect. In other DAWs it selects markers |
| | 8 | Tempo, 1 BPM per step |

### Pads

Hold **Shift** and press **pad 9** (bottom left) for DAW mode. **Pad ▲ / ▼**, to the left of the pads, switch pages.

| Page | Top row (pads 1–8) | Bottom row (pads 9–16) |
|---|---|---|
| 1 | Select track 1–8 | Arm track 1–8 for recording, or disarm it |
| 2 (**Pad ▼**) | Solo track 1–8 | Mute track 1–8 |

> [!TIP]
> Several tracks can be armed at once, and **Record** then records the same performance on all of them. If one take appears on many tracks, check the bottom row of page 1.
>
> Lights that keep blinking can have the same cause. In one test they stopped after the pads were set to Drum mode and the project, which had four armed tracks, was closed without saving and reopened. Closing without saving also discards new recordings.

**Drum mode** is on **Shift + pad 10**. The pads send their [default notes](../play/control-modes.md) on channel 10, but GarageBand plays them on the **selected track**: with a piano track selected, the pads play piano notes. Select a drum track to play drums. Keys and pads therefore cannot play two different tracks at once this way. [Logic Pro can](logic-pro.md#play-drums-on-the-pads-and-another-sound-on-the-keys).

GarageBand does keep the channel of each note, so one instrument that listens to several channels can split them. With Apple's **DLSMusicDevice** (**Smart Controls > Plug-ins**, then **AU Instruments > Apple**) on the selected track, the keys play piano and the pads play drums. Its sounds are basic. The start project [5 Just Play](start-projects.md#garageband) has this set up for six instruments. If the pads are silent, check that they are in Drum mode and not in DAW mode, which is pad 9.

### Faders

| Control | In GarageBand |
|---|---|
| Faders 1–8 | Volume of tracks 1–8 |
| Fader 9 | Master volume |
| Fader buttons 1–8 | Arm track 1–8 at first. After pressing **Arm/Select**, they select the track instead |
| Fader button 9 (**Arm/Select**) | Switches the other eight between arming and selecting |

Moving a fader does not always change the volume at once. It appears to use *pickup*: the fader first has to pass the track's current level.

### Buttons

| Button | In GarageBand |
|---|---|
| **Play** | Starts playback |
| **Stop** | Stops. The playhead stays where it is |
| **Record**, stopped | Records on the armed tracks after GarageBand's count-in, if that is on |
| **Record**, playing | Starts recording without a count-in. Press it again and playback carries on |
| **Loop** | Turns the cycle area on or off |
| **Metronome** | Turns the click on or off. The count-in setting does not change |
| **Track > / < Track** | Next or previous track |
| **Shift + < Track** | No visible effect with nine tracks |
| **Quantise** | Snaps the recording you just made to sixteenth notes |
| **Undo** | Undo |
| **Shift + Undo** | Redo |
| **Capture MIDI** | No visible effect in two tries |
| **Shift + Play** | No visible effect, stopped or playing. Use **Stop** to pause, since it keeps the playhead in place |
| **Function**, **>** | No visible effect in DAW pad mode |

<sub>Source: hardware test, 26 December 2026</sub>

## About the script

### Which script version

Novation's GarageBand article links version **3.0.0** (signed August 2024). The Focusrite account page and the [public download page](https://downloads.focusrite.com/novation/launchkey-mk4/launchkey-mk4-49) offer the newer **5.1.1** (signed July 2026). The download page calls it *Logic Script Integration 1.1*, and the only change it lists is support for the 88-key model. No source found says whether 5.1.1 is meant for GarageBand.

Both apps read the same script, so choose one version for both. With a 49, 3.0.0 is the safer choice: it was tested in GarageBand 10.4.15, and it connects to Logic Pro 13.0.1.

Both install to the same folder. To see whether a version is installed, run:

```bash
ls "/Library/Audio/Midi Device Scripts/Focusrite - Novation/"
```

<sub>Source: search summary of Novation support article 23929526371346; Focusrite download page; package contents and signatures; GarageBand 10.4.15 settings window</sub>

## Related

- [Start projects](start-projects.md), ready to play
- [Set up Logic Pro](logic-pro.md), with a comparison of both apps
- [Logic Pro controls](../daw/logic-pro.md). Do not assume that GarageBand supports everything on that page.
- [Troubleshooting](troubleshooting.md)
