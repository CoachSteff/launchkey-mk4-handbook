# Arpeggiator

Press **Arp** to turn the arpeggiator on, then hold some keys. Press **Shift + Arp** to latch it: the notes keep playing after you let go, until you play new ones.

By default only Part A feeds the arp. See **Arp Note Source** in the [Settings menu](../hardware/settings.md#arpeggiator-and-clock).

<sub>Source: UG p. 42–43, 51</sub>

## Controls

| Encoder | Parameter | On screen | Range | Default |
|---|---|---|---|---|
| 1 | Tempo | BPM | 40–240 BPM | 120 |
| 2 | Swing | Swing | −79% to +79% | 0 |
| 3 | Rate | Rate | 1/4, 1/8, 1/16, 1/32, each also as triplets | 1/16 |
| 4 | Gate | Gate | 0–95% | 50% |
| 5 | Type | Type | [Eight types](#arp-types) | Up |
| 6 | Octaves | Oct | 1–4 | 1 |
| 7 | Mutate | Mut | [0–127](#mutate) | 0 |
| 8 | Rhythm | Rytm | Patterns of rests | 0 |

> [!TIP]
> Hold **Shift** while turning an encoder to see its value without changing it. If the encoders are busy with something else, hold **Arp** and turn them.

<sub>Source: UG p. 42–47</sub>

### Tempo

Encoder 1 sets the internal tempo, which applies only when no MIDI clock comes in. With an incoming clock, the arp follows it and the screen shows that tempo instead.

<sub>Source: UG p. 44</sub>

### Swing

Swing moves the even-numbered steps (the offbeats). According to the text of the guide, positive values play them later and negative values earlier. The guide's own diagram [shows the opposite](../reference/errata.md), so trust your ears.

<sub>Source: UG p. 45</sub>

### Gate

Gate sets how much of each step the note fills. For notes longer than a step, use [Tie](#tie-accent-and-ratchet).

<sub>Source: UG p. 46</sub>

### Arp types

| Type | Order |
|---|---|
| **Up** | Lowest to highest |
| **Down** | Highest to lowest |
| **Up/Down** | Up, then down. The top and bottom notes are not repeated |
| **Up/Down 2** | Up, then down. The top and bottom notes are repeated |
| **As Played** | The order in which you pressed the keys |
| **Random** | Random |
| **Chord** | All notes together on every step |
| **Strum** | You strum the held or latched notes with the modulation wheel, as on a guitar |

<sub>Source: UG p. 46</sub>

### Mutate

Mutate adds variation to the notes. You get a new variation each time you turn the encoder or retrigger the keys. It then repeats until the next change.

| Encoder position | Possible shifts, in semitones |
|---|---|
| 0 | None |
| 1–19 | +12 |
| 20–63 | +12, −12, −7 |
| 64–100 | +12, −12, −7, +7 |
| 101–115 | +12, −12, −7, +7, +3, +4, +10 |
| 116–127 | Anything from −12 to +12 |

<sub>Source: UG p. 46–47</sub>

### Rhythm

Rhythm inserts rests. Each turn of the encoder makes a different pattern, which the screen shows as steps.

<sub>Source: UG p. 47</sub>

## Arp Pattern mode

Press **Shift + Pad 12** to edit the arp step by step on the pads.

- **Top row:** the steps. Blue steps play and unlit steps are silent. Press a pad to switch its step. The current step lights as the arp runs.
- **Bottom row:** an extra function for the step above it.
- **Function button:** changes what the bottom row edits.

> [!WARNING]
> Turning the Rhythm encoder overwrites the steps you have edited here.

### Tie, Accent and Ratchet

| Function | Colour | Effect on the step |
|---|---|---|
| **Accent** | Orange | Raises velocity by 30, up to 127 |
| **Ratchet** | Yellow | Plays the note twice at double speed. At 1/16 you get two 1/32 notes |
| **Tie** | Red | Joins the step to the next one by raising its gate to 110% |

If a step has both Accent and Ratchet, both notes are accented.

<sub>Source: UG p. 47–49</sub>
