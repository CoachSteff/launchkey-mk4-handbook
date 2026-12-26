# Feature controls

Many of the Launchkey's functions can be read and changed with Control Changes sent to the **DAW In** port.

| Action | Channel | Status byte |
|---|---|---|
| Change a value | 7 | `B6h` (182) |
| Ask for a value | 8 | `B7h` (183) |
| Replies and confirmations | 7 | `B6h` (182) |

For example, `B6h 49h 7Fh` should turn the arp on, assuming that 127 means On.

## Turn them on

| | Hexadecimal | Decimal |
|---|---|---|
| Enable all | `9Fh 0Bh 7Fh` | `159 11 127` |
| Disable | `9Fh 0Bh 00h` | `159 11 0` |

You need this in standalone mode. In [DAW mode](daw-mode.md) every feature control already listens, but only a few send confirmations. There, these messages switch between full confirmation and the usual DAW set.

<sub>Source: PRG p. 21</sub>

## Reading the tables

- **Saved:** the value survives a power cycle.
- **Always on:** fully enabled in DAW mode, including confirmations.
- **Nibble-split:** two CCs form one 8-bit value. The low four bits of the first CC become the high half, and those of the second the low half.
- A blank *Values* column means that the guide does not list the values.

## Modes

| CC (dec) | CC (hex) | Feature | Values | Notes |
|---|---|---|---|---|
| 29 | `1Dh` | Pad mode | [Table](daw-mode.md#read-and-select-modes) | Always on |
| 30 | `1Eh` | Encoder mode | [Table](daw-mode.md#read-and-select-modes) | Always on |
| 31 | `1Fh` | Fader mode | [Table](daw-mode.md#read-and-select-modes) | Always on |
| 63 | `3Fh` | Shift | | Always on |
| 116 | `74h` | Power-on pad mode | | Saved |
| 117 | `75h` | Power-on encoder mode | | Saved |
| 118 | `76h` | Power-on fader mode | | Saved |

## Scale and Chord Map

| CC (dec) | CC (hex) | Feature | Values | Notes |
|---|---|---|---|---|
| 60 | `3Ch` | Scale behaviour | | [Misprinted as 6](../reference/errata.md) |
| 61 | `3Dh` | Scale root note | | Always on |
| 62 | `3Eh` | Scale type | | Always on |
| 74 | `4Ah` | Scale mode | On/Off | |
| 122 | `7Ah` | Chord Map Adventure | 1–5 | |
| 123 | `7Bh` | Chord Map Explore | 1–8 | |
| 124 | `7Ch` | Chord Map Spread | 0–2 | |
| 125 | `7Dh` | Chord Map Roll | 0–100 ms | |

## Arpeggiator

| CC (dec) | CC (hex) | Feature | Values | Notes |
|---|---|---|---|---|
| 2 and 34 | `02h` and `22h` | Swing | Percentage, signed 14-bit (two's complement) | |
| 3 and 35 | `03h` and `23h` | Tempo | | |
| 4 and 36 | `04h` and `24h` | Rhythm pattern | Bitmask | Nibble-split |
| 5 and 37 | `05h` and `25h` | Ties | Bitmask | Nibble-split |
| 6 and 38 | `06h` and `26h` | Accents | Bitmask | Nibble-split |
| 7 and 39 | `07h` and `27h` | Ratchets | Bitmask | Nibble-split |
| 73 | `49h` | Arp | On/Off | |
| 79 | `4Fh` | Part that feeds the arp | 0 Part A, 1 Part B | Saved |
| 85 | `55h` | Type | | |
| 86 | `56h` | Rate, including triplets | | |
| 87 | `57h` | Octaves | | |
| 88 | `58h` | Latch | On/Off | |
| 89 | `59h` | Gate length | Percentage | |
| 90 | `5Ah` | Minimum gate | Milliseconds | |
| 92 | `5Ch` | Mutate | | |
| 107 | `6Bh` | Velocity from keys, or fixed | | Saved |

## Keyboard parts and MIDI channels

| CC (dec) | CC (hex) | Feature | Values | Notes |
|---|---|---|---|---|
| 77 | `4Dh` | Part mode | 0 Part A, 1 Part B, 2 Split, 3 Layer | |
| 78 | `4Eh` | Split point | MIDI note, at the default octave | |
| 100 | `64h` | Part A channel | 0–15 | Saved |
| 101 | `65h` | Part B channel | 0–15 | Saved |
| 102 | `66h` | Chords channel | 0–15 | Saved |
| 103 | `67h` | Drums channel | 0–15 | Saved |

Channel values start at 0 here, so 0 means MIDI channel 1.

## Velocity and aftertouch

| CC (dec) | CC (hex) | Feature | Values | Notes |
|---|---|---|---|---|
| 104 | `68h` | Velocity curve, keys | | Saved |
| 105 | `69h` | Velocity curve, pads | | Saved |
| 106 | `6Ah` | Fixed velocity | | Saved |
| 108 | `6Ch` | Pad aftertouch type | | Saved |
| 109 | `6Dh` | Pad aftertouch threshold | | Saved |

## DAW surface

| CC (dec) | CC (hex) | Feature | Values | Notes |
|---|---|---|---|---|
| 68 | `44h` | 14-bit output for analogue controls | On/Off | |
| 69 | `45h` | Relative encoder output | On/Off | |
| 70 | `46h` | Fader pickup | On/Off | |
| 71 | `47h` | Touch events | On/Off | |
| 76 | `4Ch` | Send the keys' notes to the DAW port | On/Off | |
| 83 | `53h` | Active colour for DAW Drum mode | | |
| 84 | `54h` | DAW control of Drum mode | On/Off | [Details](daw-mode.md#drum-layout) |

## Display, clock and other settings

| CC (dec) | CC (hex) | Feature | Values | Notes |
|---|---|---|---|---|
| 110 | `6Eh` | MIDI clock output | On/Off | Saved |
| 111 | `6Fh` | LED brightness | 0–127 | Saved |
| 112 | `70h` | Screen brightness | 0–127 | Saved |
| 113 | `71h` | Temporary display timeout | Tenths of a second. 0 is the minimum, 1 second | Saved |
| 114 | `72h` | Vegas mode | On/Off | Saved |
| 115 | `73h` | External feedback | On/Off | Saved |
| 119 | `77h` | Custom Mode fader pickup | 0 Jump, 1 Pickup | Saved |

<sub>Source: PRG p. 22–23</sub>

> [!WARNING]
> Some of these numbers match button CCs in [DAW mode](daw-mode.md#buttons): 74, 76, 102 to 105 and 115 to 118, among others. The channel tells them apart. On channel 7, CC 117 sets the power-on encoder mode; it is not the Record button.
