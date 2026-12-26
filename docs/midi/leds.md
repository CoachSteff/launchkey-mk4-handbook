# LED colours

To colour an LED, send a message to the DAW port with the same note or CC number that the control sends. See the [control map](daw-mode.md#control-map). The channel sets the behaviour, and the velocity or value sets the colour.

| Behaviour | Everything except Drum mode | Drum mode |
|---|---|---|
| Steady | Channel 1 | Channel 10 |
| Flashing | Channel 2 | Channel 11 |
| Pulsing | Channel 3 | Channel 12 |
| Brightness (single-colour LEDs) | Channel 4, CC only | |

The Drum mode channels work only after the DAW has [taken control of Drum mode](daw-mode.md#drum-layout).

<sub>Source: PRG p. 14</sub>

## Examples

| Goal | Hexadecimal | Decimal |
|---|---|---|
| Pad 1 steady red (5), DAW layout | `90h 60h 05h` | `144 96 5` |
| Pad 1 flashing green (21) | `91h 60h 15h` | `145 96 21` |
| Pad 9 pulsing blue (45) | `92h 70h 2Dh` | `146 112 45` |
| Fader button 1 steady red | `B0h 25h 05h` | `176 37 5` |
| Bottom-left pad steady yellow (13), Drum layout | `99h 24h 0Dh` | `153 36 13` |

These were derived from the rules above and have not been tested on hardware. For the brightness message, see the [errata](../reference/errata.md) first: the guide's text and its example disagree.

## Flashing and pulsing

Both follow incoming MIDI clock. Without a clock, they use the last tempo received, or 120 BPM.

- **Flashing** alternates between the steady or pulsing colour already set and the flashing colour, spending equal time on each. One cycle lasts one beat.
- **Pulsing** fades between about 25% and full brightness. It rises over half a beat and falls over the next one and a half, so one cycle lasts two beats.

<sub>Source: PRG p. 16</sub>

## Palette

![The 128 palette colours with decimal and hexadecimal numbers](../assets/palette.svg)

These swatches reproduce the colours printed in the guide. The LEDs may look different.

<sub>Source: PRG p. 15</sub>

## RGB colours

Pads and fader buttons also accept any colour over SysEx:

| Target | Message |
|---|---|
| Pad | `F0h 00h 20h 29h 02h 14h 01h 43h <pad> <R> <G> <B> F7h` |
| Fader button | `F0h 00h 20h 29h 02h 14h 01h 53h <button> <R> <G> <B> F7h` |

On the Mini, use `13h` instead of `14h`. SysEx data bytes have seven bits, so red, green and blue each run from 0 to 127.

<sub>Source: PRG p. 16–17</sub>
