# Encoder, pad and fader modes

The encoders, pads and faders each have their own set of modes. Changing one does not affect the others. Modes marked *DAW only* need a connected DAW.

## Encoder modes

Hold **Shift** and press a pad in the **top** row:

| Pad | Mode | Available |
|---|---|---|
| 1 | Plugin | DAW only |
| 2 | Mixer | DAW only |
| 3 | Sends | DAW only |
| 4 | Transport | DAW only |
| 5–8 | Custom 1–4 | Always |

The current mode is bright pink, other available modes are dim pink, and unavailable ones are unlit.

The arp, Scale mode and Chord Map can also take over the encoders. See [Buttons you can hold](../hardware/shortcuts.md#buttons-you-can-hold). For the DAW modes, see [Common controls](../daw/common.md#encoder-modes).

<sub>Source: UG p. 21, 28, 31, 42</sub>

## Pad modes

Hold **Shift** and press a pad in the **bottom** row:

| Pad | Mode | Available |
|---|---|---|
| 9 | [DAW](../daw/common.md#pad-modes) | DAW only |
| 10 | [Drum](#drum-mode) (default) | Always |
| 11 | [User Chord](chords.md#user-chord) | Always |
| 12 | [Arp Pattern](arpeggiator.md#arp-pattern-mode) | Always |
| 13–16 | Custom 1–4 | Always |

The current mode is bright blue, other available modes are dim blue, and unavailable ones are unlit. [Chord Map](chords.md#chord-map) has its own button.

<sub>Source: UG p. 23</sub>

### Drum mode

The pads play notes C1 to D♯2 on MIDI channel 10 by default, from bottom left to top right.

![Default notes in Drum mode](../assets/pads-drum.svg)

The notes run in blocks of four: up the left half first, then the right half. The pads are blue, or the colour of the selected track when a DAW is connected.

<sub>Source: UG p. 24, 61–62; PRG p. 12</sub>

## Fader modes

Hold **Shift** and press a fader button:

| Fader button | Mode | Available |
|---|---|---|
| 1 | Volume | DAW only |
| 2 | Custom 1 (default) | Always |
| 3 | Custom 2 | Always |
| 4 | Custom 3 | Always |
| 5 | Custom 4 | Always |

The fader buttons always follow the faders' mode.

<sub>Source: UG p. 25</sub>

## Custom Modes

Custom Modes send MIDI messages that you define in [Novation Components](../start/setup.md#update-the-firmware). There are four each for the encoders, pads and faders. The fader Custom Modes include the fader buttons.

- **Names.** The screen shows the names you give to modes and controls. An unnamed control shows its MIDI destination, such as `CC 21`.
- **Length.** The screen shows only 16 characters, so keep names short.
- **Encoder pages.** Each encoder Custom Mode has two pages. **Encoder ▼** goes to page 2 and **Encoder ▲** back to page 1. The lit button shows where you can go.
- **Unassigned fader buttons** show `No Control`.

> [!CAUTION]
> In standalone mode, the transport, workflow and Track buttons already send CCs on MIDI channel 16. Avoid clashes if your Custom Modes use that channel. See [Standalone mode](../midi/overview.md#standalone-mode).

<sub>Source: UG p. 22, 24, 26–27; PRG p. 7</sub>
