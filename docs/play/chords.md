# Chord modes

| Mode | What it does | How to start |
|---|---|---|
| [Chord Map](#chord-map) | Offers ready-made chords that fit your scale | **Chord Map** button |
| [User Chord](#user-chord) | Stores your own chords on the pads | **Shift + Pad 11** |
| [Fixed Chord](#fixed-chord) | Plays one chord shape from any key | **Fixed Chord** button |

> [!NOTE]
> Chord modes send on MIDI channel 3 by default, not on the keys' channel. If you hear nothing, change **Chords Channel** in the [Settings menu](../hardware/settings.md#midi-channels).

<sub>Source: UG p. 30, 39, 41</sub>

## Chord Map

Set the key and scale in [Scale mode](scales.md), then press **Chord Map**.

![Chord Map pad layout](../assets/pads-chord-map.svg)

- The **blue pads** play eight chords. The screen shows the chord's name and notes.
- The **orange pads** change how the chords are performed.
- The **encoders** change which chords you get, and how they sound.

| Parameter | Effect | Range over MIDI |
|---|---|---|
| Adventure | Selects the chord bank, together with Explore | 1–5 |
| Explore | Selects the chord bank, together with Adventure | 1–8 |
| Spread | Changes how the chord sounds | 0–2 |
| Roll | Changes how the chord sounds | 0–100 ms |

Each scale has a chord set of 40 banks: 5 Adventure steps × 8 Explore steps, with eight chords in each bank. Higher values give stranger chords. The [scale list](scales.md#available-scales) shows which chord set each scale uses.

> [!TIP]
> If the encoders are busy with something else, hold **Chord Map** and turn them.

<sub>Source: UG p. 30–33; PRG p. 23</sub>

### Performance pads

Hold a performance pad, then press a chord pad repeatedly. Only one performance pad works at a time. The cycle restarts when you change chord or let go of the performance pad.

| Pad | Name | Each press of the chord pad plays |
|---|---|---|
| 6 | Manual Arp Up | The next note, lowest to highest |
| 14 | Manual Arp Down | The next note, highest to lowest |
| 7 | Inversion Up | The next inversion up |
| 15 | Inversion Down | The next inversion down |
| 8 | Split: Bass + Chord | First the bass note, then the other notes |
| 16 | Split: Left and Right | First the two lowest notes, then the other notes |

In both Split modes the first press plays straight, and the second follows the Roll setting.

**To latch a performance pad**, press **>** so that it lights white, then press the pad. Pads now toggle on and off. Turning latch off also turns off any active performance pad.

<sub>Source: UG p. 33–38</sub>

### Inversions step by step

For a C major triad:

| Press | Inversion Up | Inversion Down |
|---|---|---|
| Without the performance pad | C3 E3 G3 | C3 E3 G3 |
| 1st | C4 E3 G3 (1st inversion) | C3 E3 G2 (2nd inversion) |
| 2nd | C4 E4 G3 (2nd inversion) | C3 E2 G2 (1st inversion) |
| 3rd | C4 E4 G4 (octave up) | C2 E2 G2 (octave down) |
| 4th | C3 E3 G3 (back to the start) | C3 E3 G3 (back to the start) |

<sub>Source: UG p. 37</sub>

## User Chord

Press **Shift + Pad 11**. Empty pads are unlit, stored chords are blue, and a playing chord is white.

### Store a User Chord

1. Hold an empty pad. The screen shows a keyboard.
2. Play up to six notes, together or one at a time. The screen names the chord. Extra notes are ignored.
3. Release the pad.

### Transpose the User Chords

| Buttons | Step | Limit |
|---|---|---|
| **Pad ▲ / ▼** | 1 semitone | 12 semitones either way |
| **Shift + Pad ▲ / ▼** | 1 octave | 3 octaves either way |

This moves the whole bank of chords.

### Delete a User Chord

Hold **Function**. Pads with a chord turn red and the screen shows `Delete Chord!`. Press the pad you want to clear.

<sub>Source: UG p. 39–41</sub>

## Fixed Chord

### Store a Fixed Chord

1. Hold **Fixed Chord**.
2. Play up to six notes, together or one at a time.
3. Release the button. It lights, and every key now plays that chord shape.

Press **Fixed Chord** to turn the mode off and on again. It keeps the last chord. Storing a new chord replaces the old one.

### Clear a Fixed Chord

Hold **Fixed Chord**, press any single key, then release the button.

<sub>Source: UG p. 41–42</sub>
