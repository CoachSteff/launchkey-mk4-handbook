# Logic Pro

This page lists what the Launchkey controls in Logic Pro. To connect it first, see [Set up Logic Pro](../start/logic-pro.md).

## Control chart

> [!NOTE]
> This chart comes from the User Guide and from Novation's script, version 3.0.0. Part of it was tried on a Launchkey MK4 49 with Logic Pro 13.0.1. See [what was tested](#what-was-tested).

The **encoders** are the eight round knobs above the pads.

### Encoders (knobs)

Hold **Shift** and press a pad in the top row to choose the mode. **Encoder ▲ / ▼** change page.

| Mode | Page | Encoders 1–8 |
|---|---|---|
| **Plugin** (Shift + pad 1) | 1 | Smart Controls 1–8 of the selected track |
| | 2 | Smart Controls 9–16 |
| **Mixer** (Shift + pad 2) | 1 | Volume of the eight tracks in the bank |
| | 2 | Pan of those tracks |
| | 3 | [EQ of the selected track](#mixer-mode-eq) |
| **Sends** (Shift + pad 3) | 1–12 | Page 1 sets the first send of each track in the bank, page 2 the second, and so on |
| **Transport** (Shift + pad 4) | 1 | Playhead, zoom, cycle start, cycle end, marker, –, –, tempo. See [Transport encoder mode](common.md#transport-encoder-mode) |

### Pads

Hold **Shift** and press **pad 9** for DAW mode. **Function** switches between Mixer and Live Loops.

| Page | Top row (pads 1–8) | Bottom row (pads 9–16) |
|---|---|---|
| Mixer 1 | Select track | Arm track for recording |
| Mixer 2 (**Pad ▼**) | Solo track | Mute track |
| Live Loops (**Function**) | Play, stop or record a loop of the selected track | Start a scene |

### Faders

| Control | In Logic Pro |
|---|---|
| Faders 1–8 | Volume of the eight tracks in the bank |
| Fader 9 | Master volume |
| Fader buttons 1–8 | Arm the track. After pressing **Arm/Select**, select it instead |
| Fader button 9 (**Arm/Select**) | Switches the other eight between arming and selecting |

A fader may do nothing until it passes the track's current volume. That is Logic's **Pickup mode**, which was on in our test. It is under **Logic Pro > Settings > Control Surfaces > General**.

### Buttons

| Button | In Logic Pro |
|---|---|
| **Play** | Starts playback, or stops it when it is running |
| **Stop** | Stops |
| **Record** | Records on the armed tracks |
| **Loop** | Turns Cycle mode on or off |
| **Metronome** | Turns the click on or off |
| **Track > / < Track** | Next or previous track. With **Shift**, the next or previous eight |
| **Quantise** | Quantises the selected regions, cells or notes |
| **Undo** | Undo. **Shift + Undo** is redo |
| **Capture MIDI** | Turns what you just played into a region, even if you were not recording. Logic calls this [Flashback Capture](https://support.apple.com/guide/logicpro/capture-your-most-recent-midi-performance-lgcpdc0bf889/mac) |
| **Shift + Play** | Nothing is assigned to it in script 3.0.0, although [the User Guide](common.md#transport-buttons) says it pauses |

<sub>Source: UG p. 53–64, 77–83; Novation script 3.0.0; Logic Pro 13.0.1 settings window</sub>

### What was tested

These controls did what the chart says:

| Part | Tried |
|---|---|
| Encoders, Plugin mode | Encoder 1 on both pages |
| Encoders, Mixer mode | Encoder 3 on the Volume and Pan pages |
| Encoders, Transport mode | Encoder 8: one BPM per click |
| Pads, DAW mode | Pad 9 on the second page: mute |
| Pads, Drum mode | Play a drum track [while the keys play another track](../start/logic-pro.md#play-drums-on-the-pads-and-another-sound-on-the-keys) |
| Faders | Fader 1 |
| Buttons | **Play** (start and stop), **Loop**, **Metronome**, **< Track**, **Capture MIDI** |

Everything else in the chart is untested, including Sends, EQ, Live Loops, solo, select, arm, the fader buttons, **Stop**, **Record**, **Quantise** and **Undo**.

<sub>Source: hardware test, 26 December 2026</sub>

## Encoder modes

### Plugin mode

The encoders control the Smart Controls of the selected plugin or instrument. If there are more than eight, use **Encoder ▲ / ▼** to change page. Script 3.0.0 has two pages, so it reaches the first sixteen. To see the Smart Controls in Logic, press **B** on your Mac's keyboard.

The Smart Controls can be spread over several tabs, so an encoder may turn a knob on a tab you are not looking at. The Launchkey's screen shows the name. With the sound Pressure Drop Bass, encoder 1 changed **Delay** on the Transform tab, and on page 2 **Pitch Decay** on the Controls tab.

<sub>Source: UG p. 77; Novation script 3.0.0; hardware test, 26 December 2026</sub>

### Mixer mode: EQ

Mixer mode has three pages: Volume, Pan and EQ. Press **Encoder ▼** to reach EQ.

> [!WARNING]
> Opening the EQ page adds an EQ plugin to the track if it has none.

| Encoder | Controls | On screen |
|---|---|---|
| 1 | Band 2 frequency | Low Shelf |
| 2 | Band 2 gain | Low Shelf |
| 3 | Band 4 frequency | Low Mid |
| 4 | Band 4 gain | Low Mid |
| 5 | Band 6 frequency | High Mid |
| 6 | Band 6 gain | High Mid |
| 7 | Band 7 frequency | High Shelf |
| 8 | Band 7 gain | High Shelf |

Odd encoders set frequency and even encoders set gain.

<sub>Source: UG p. 78–79</sub>

## DAW pad mode

Press **Function** to switch between Mixer and Live Loops.

<sub>Source: UG p. 80</sub>

### Mixer

**Pad ▲ / ▼** switch between two pages:

| Page | Top row | Bottom row |
|---|---|---|
| Select/Arm (default) | Select a track, in the track's colour | Arm a track: bright red when armed, dim red when not |
| Solo/Mute | Solo a track | Mute a track |

Use **< Track / Track >** to move by one track, or with **Shift** by eight. Send and main output tracks appear here too.

<sub>Source: UG p. 81</sub>

### Live Loops

The **top row** holds the loops of the selected track:

| To… | Do this |
|---|---|
| Play a loop | Press its pad. It pulses green while playing |
| Stop a loop | Press its pad again |
| Cue the next loop | Press another pad. It starts according to **Quantize Start** in the Live Loops window |
| Record a loop | Press an unlit pad, which flashes red. Press it again to stop recording and play the loop |

The **bottom row** triggers scenes: columns with one loop from each track. Scenes do not start recording in empty slots.

**Pad ▲ / ▼** move between tracks, and **< Track / Track >** scroll through loops and scenes.

To change a loop's colour in Logic, choose **View > Show Colors**, select the loop and click a colour.

<sub>Source: UG p. 81–83</sub>
