# Ports, SysEx and standalone mode

This section is for writing software that talks to the Launchkey. Unless stated otherwise, it covers the regular Launchkey MK4 (25, 37, 49 and 61 keys). The Mini models differ slightly.

## Ports

Over USB, the Launchkey has two interfaces, each with an input and an output:

| Interface | On Windows | Use |
|---|---|---|
| **MIDI** In/Out | First interface | Keys, wheels, pads, Custom Modes and external MIDI |
| **DAW** In/Out | Second interface | DAWs and other software that controls the surface |

The 5-pin **MIDI Out** socket sends the same data as the USB MIDI port sends to the computer, except replies to requests from the computer.

<sub>Source: PRG p. 5</sub>

## Message conventions

- The Launchkey sends Note On with velocity 0 instead of Note Off. It accepts both.
- MIDI channels here count from 1. In a status byte they count from 0, so `B6h` is a Control Change on channel 7.
- Every SysEx message starts with this header, in both directions:

| Model | Hexadecimal | Decimal |
|---|---|---|
| Regular (including the 49) | `F0h 00h 20h 29h 02h 14h` | `240 0 32 41 2 20` |
| Mini | `F0h 00h 20h 29h 02h 13h` | `240 0 32 41 2 19` |

A command byte and its data follow:

| Command | Use |
|---|---|
| `01h` | [Set an RGB colour](leds.md#rgb-colours) |
| `04h` | [Configure a display](screen.md#configure-a-display) |
| `06h` | [Set text](screen.md#set-text) |
| `09h` | [Send a bitmap](screen.md#bitmap) |

<sub>Source: PRG p. 5, 16–20</sub>

## Standalone mode

The Launchkey powers up in standalone mode, also called MIDI mode. The DAW port is not used. The buttons below send Control Changes on **channel 16** (status `BFh`, 191) through the USB MIDI port and the DIN socket.

![CC numbers in standalone mode](../assets/midi-standalone.svg)

| Button | CC (dec) | CC (hex) |
|---|---|---|
| Capture MIDI | 74 | `4Ah` |
| Quantise | 75 | `4Bh` |
| Metronome | 76 | `4Ch` |
| Undo | 77 | `4Dh` |
| Track > | 102 | `66h` |
| < Track | 103 | `67h` |
| Record | 117 | `75h` |
| Loop | 118 | `76h` |
| Play | – | MIDI Real-Time Start |
| Stop | – | MIDI Real-Time Stop |

On the Mini, only Record sends a CC (117). Play sends Start and Shift + Play sends Stop.

<sub>Source: PRG p. 6–7</sub>
