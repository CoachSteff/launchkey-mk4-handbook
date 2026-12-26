# DAW mode

DAW mode gives software full control of the surface. Everything on this page uses the **DAW** USB port.

## Turn it on and off

| | Hexadecimal | Decimal |
|---|---|---|
| Enable | `9Fh 0Ch 7Fh` | `159 12 127` |
| Disable | `9Fh 0Ch 00h` | `159 12 0` |

When your software connects, enable DAW mode first and then any [feature controls](feature-controls.md) you need. When it exits, disable DAW mode so that the Launchkey returns to standalone mode.

On entry, the pads are in DAW mode, the encoders in Plugin mode and the faders in Volume mode. Your software should set up each area.

<sub>Source: PRG p. 8, 10</sub>

## Control map

![CC and note numbers in DAW mode](../assets/midi-daw-mode.svg)

Pads show note numbers. Everything else shows CC numbers. The same numbers [set the LED colours](leds.md).

### Buttons

| Button | Dec | Hex |
|---|---|---|
| Encoder ▲ | 51 | `33h` |
| Encoder ▼ | 52 | `34h` |
| Shift | 63 | `3Fh` |
| Capture MIDI | 74 | `4Ah` |
| Quantise | 75 | `4Bh` |
| Metronome | 76 | `4Ch` |
| Undo | 77 | `4Dh` |
| Track > | 102 | `66h` |
| < Track | 103 | `67h` |
| > (Scene Launch) | 104 | `68h` |
| Function | 105 | `69h` |
| Pad ▲ | 106 | `6Ah` |
| Pad ▼ | 107 | `6Bh` |
| Play | 115 | `73h` |
| Stop | 116 | `74h` |
| Record | 117 | `75h` |
| Loop | 118 | `76h` |

The figure gives no number for Settings, Octave, Scale, Chord Map, Arp or Fixed Chord.

<sub>Source: PRG p. 8–9</sub>

> [!NOTE]
> Recorded from a Launchkey MK4 49 under GarageBand with Novation's script 3.0.0, and not in the guide:
> - **Shift** arrives on channel 7 (`B6h`), the other buttons above on channel 1 (`B0h`).
> - **Shift + < Track** sends CC 109 (`6Dh`) on channel 1 instead of CC 103.
> - The encoders send relative values on CC 85–92 in Plugin, Mixer and Sends modes too. [Feature control 69](feature-controls.md#daw-surface) offers that setting.

### Encoders

| Mode | Output | Channel | Encoder 1–8 |
|---|---|---|---|
| Plugin, Mixer, Sends | Absolute | 16 (`BFh`) | CC 21–28 (`15h`–`1Ch`) |
| Transport | Relative | 16 (`BFh`) | CC 85–92 (`55h`–`5Ch`) |

- **Absolute:** send a position back to an encoder and it continues from there.
- **Relative:** 64 (`40h`) means no movement. Higher values are clockwise steps and lower values anticlockwise. So 65 is one step clockwise and 63 one step anticlockwise.

<sub>Source: PRG p. 12–13</sub>

### Faders and fader buttons

In Volume mode, on channel 16 (`BFh`):

| | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|
| Fader CC | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 |
| Button CC | 37 | 38 | 39 | 40 | 41 | 42 | 43 | 44 | 45 |

In hexadecimal: faders `05h`–`0Dh`, buttons `25h`–`2Dh`.

<sub>Source: PRG p. 13</sub>

### Touch events

If you enable [touch events](feature-controls.md#daw-surface) (CC 71), touching an encoder or fader sends its CC number on **channel 15** (`BEh`): 127 on touch, 0 on release. For example, fader 1 sends `BEh 05h 7Fh`, then `BEh 05h 00h`.

<sub>Source: PRG p. 13, 22</sub>

## Pads

### DAW layout

Notes on **channel 1** (`90h`), with aftertouch on `A0h` if polyphonic aftertouch is on.

| Row | Decimal | Hexadecimal |
|---|---|---|
| Top (pads 1–8) | 96–103 | `60h`–`67h` |
| Bottom (pads 9–16) | 112–119 | `70h`–`77h` |

<sub>Source: PRG p. 11</sub>

### Drum layout

Drum mode normally stays on the MIDI port, even in DAW mode. To handle it, and its colours, from the DAW port, switch it over:

| | Hexadecimal | Decimal |
|---|---|---|
| DAW controls Drum mode | `B6h 54h 01h` | `182 84 1` |
| Back to standalone | `B6h 54h 00h` | `182 84 0` |

The pads then send notes on **channel 10** (`99h`), with polyphonic aftertouch on `A9h`:

![Note numbers in Drum mode](../assets/pads-drum.svg)

<sub>Source: PRG p. 12</sub>

## Read and select modes

The Launchkey reports each mode change on **channel 7** (`B6h`, 182). Send the same message to change the mode yourself. Your software should follow the reports, because users change modes from the keyboard.

| Value | Pads, CC 29 (`1Dh`) | Encoders, CC 30 (`1Eh`) | Faders, CC 31 (`1Fh`) |
|---|---|---|---|
| 1 (`01h`) | Drum | Mixer | Volume |
| 2 (`02h`) | DAW | Plugin | |
| 4 (`04h`) | User Chord | Sends | |
| 5 (`05h`) | Custom 1 | Transport | |
| 6 (`06h`) | Custom 2 | Custom 1 | Custom 1 |
| 7 (`07h`) | Custom 3 | Custom 2 | Custom 2 |
| 8 (`08h`) | Custom 4 | Custom 3 | Custom 3 |
| 9 (`09h`) | | Custom 4 | Custom 4 |
| 13 (`0Dh`) | Arp Pattern | | |
| 14 (`0Eh`) | Chord Map | | |
| 15 (`0Fh`) | DAW Drum | | |

For example, `B6h 1Eh 05h` puts the encoders in Transport mode.

<sub>Source: PRG p. 10–11</sub>

## Mini models

The Mini uses the same numbers for the buttons it has: Shift, Play, Record, Pad ▲ / ▼, >, Function and Encoder ▲ / ▼. The guide's decimal figure for the Mini's encoder buttons [is wrong](../reference/errata.md).

<sub>Source: PRG p. 9</sub>
