# Settings menu

Press **Settings** to open the menu, and press it again to leave. While it is open it takes over the screen, pads and encoders. Your previous modes come back when you leave.

- **Pad ▲ / Pad ▼** move between settings.
- **< Track / Track >**, encoder 1 or the pads change the value.

<sub>Source: UG p. 50</sub>

## MIDI channels

| Setting | Values | Default | What it does |
|---|---|---|---|
| Part A Channel | 1–16 | 1 | Channel for [Part A](../play/keyboard.md#parts-split-and-layer) |
| Part B Channel | 1–16 | 2 | Channel for Part B |
| Chords Channel | 1–16 | 3 | Channel for the [chord modes](../play/chords.md) |
| Drums Channel | 1–16 | 10 | Channel for [Drum mode](../play/control-modes.md#drum-mode) |

## Feel and velocity

| Setting | Values | Default | What it does |
|---|---|---|---|
| Vel Curve (Keys) | Soft, Normal, Hard, Fixed | Normal | How the keys respond to touch. On the Launchkey MK4 49 we tested, the last option was called *Off* on the screen; a key then sent velocity 120, the Fixed Velocity value |
| Vel Curve (Pads) | Soft, Normal, Hard, Fixed | Normal | How the pads respond to touch |
| Fixed Velocity | 1–127 | 120 | Velocity used by the Fixed curve. The guide says it also sets the arp accent value ([but see errata](../reference/errata.md)) |
| Pad Aftertouch | Off, Channel, Poly | Poly | Type of aftertouch the pads send |
| Pad AT Threshold | Low, Normal, High | Normal | How hard to press before aftertouch starts |

## Arpeggiator and clock

| Setting | Values | Default | What it does |
|---|---|---|---|
| Arp Velocity | On, Off | On | On: follow the velocity of the keys. Off: always 100 |
| Arp Note Source | Part A, Part B | Part A | Which part feeds the [arpeggiator](../play/arpeggiator.md) |
| MIDI Clock Out | On, Off | On | Send MIDI clock |

## Display and lights

| Setting | Values | Default | What it does |
|---|---|---|---|
| LED Brightness | 1–10 | 8 | Brightness of buttons and pads |
| Screen Brightness | 1–10 | 8 | Brightness of the screen |
| Display Timeout | 1–10 | 5 | How many seconds temporary messages stay on the screen |
| External Feedback | On, Off | On | Let incoming MIDI light the matching pads in Drum and Custom modes |
| Vegas Mode | On, Off | Off | The guide does not say what it does |

## Faders and power-on modes

| Setting | Values | Default | What it does |
|---|---|---|---|
| Fader Pickup Type | Jump, Pickup | Jump | Jump: send as soon as a fader moves. Pickup: wait until the fader reaches the parameter's current value, which avoids sudden jumps |
| Power On Modes: Fader | Custom 1–4 | Custom 1 | Fader mode at power-on |
| Power On Modes: Encoder | Custom 1–4 | Custom 1 | Encoder mode at power-on |
| Power On Modes: Pad | Drum to Custom 4 | Drum | Pad mode at power-on |

<sub>Source: UG p. 51–52</sub>

> [!TIP]
> Most of these can also be changed over MIDI. See [Feature controls](../midi/feature-controls.md).
