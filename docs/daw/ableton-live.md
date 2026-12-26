# Ableton Live

This page covers what differs from the [common controls](common.md).

## Navigation

A 2 × 8 focus ring in Session view shows which clips the pads control.

| Buttons | Action |
|---|---|
| **< Track / Track >** | Select a track. Live soft-arms it so that you can play it at once |
| **Shift + < Track / Track >** | Move the focus ring by eight tracks |
| **Pad ▲ / ▼** | Move the focus ring up or down |

The ring follows the selected track only when you go past its edge.

<sub>Source: UG p. 64–65</sub>

## Encoder modes

### Plugin mode

The encoders control eight parameters of the selected device.

- **Encoder ▲ / ▼** move between pages of parameters.
- **Shift + Encoder ▲ / ▼** move between devices on the track.

<sub>Source: UG p. 66</sub>

### Transport mode

| Encoder | Arrangement view | Session view |
|---|---|---|
| 1 | Playback position | |
| 2 | Horizontal zoom, centred on the playback position | Move between tracks |
| 3 | Vertical zoom (track height) | Move between clips |
| 4 | Loop start | |
| 5 | Loop end | |
| 6 | Marker selection | |
| 7 | Not used | |
| 8 | Tempo | |

<sub>Source: UG p. 67–68</sub>

## Pad modes

| Mode | Buttons | Use |
|---|---|---|
| [Clip](#clip-mode) | **Shift + Pad 9**, once | Launch clips |
| [Sequencer](#sequencer-mode) | **Shift + Pad 9**, twice | Edit MIDI clips step by step |
| Drum | **Shift + Pad 10** | Play a Drum Rack |

The screen shows which mode you are in.

<sub>Source: UG p. 68</sub>

### Clip mode

| Pad | Meaning |
|---|---|
| Unlit | Empty slot |
| Clip colour | Clip available |
| Flashing green | Cued to play |
| Pulsing green | Playing |
| Flashing red | Cued to record |
| Pulsing red | Recording |

Press **>** to launch the whole scene.

Press **Function** to change what the bottom row does:

| Bottom row | Press to | Colours |
|---|---|---|
| Clip launch (default) | Launch a clip | As above |
| Stop | Stop the clip playing on that track | Bright red when a clip is playing, otherwise dim red |
| Mute | Mute or unmute the track | Bright yellow when active, dim yellow when muted |
| Solo | Solo or unsolo the track | Bright blue when soloed, otherwise dim blue |

<sub>Source: UG p. 69–71</sub>

### Sequencer mode

Each pad is a sixteenth-note step, so the 16 pads show one bar: 1–8 on the top row and 9–16 on the bottom row. Active steps use the clip's colour, and a white pad shows the playback position.

| Selected in Live | What the pads show |
|---|---|
| MIDI track, no clip | Nothing. Adding a step creates a clip in the selected slot |
| MIDI track and clip | The clip's sequence, ready to edit |
| Audio track | Nothing. Only MIDI tracks can be sequenced |

| To… | Do this |
|---|---|
| See or add the next 16 steps | **Pad ▼**. **Pad ▲** goes back |
| Double the clip with a copy of itself | **Function + Pad ▼** |
| Copy a step | Hold **Function**, hold the step, then press an empty step |
| Choose another clip | Press **>**, then press a pad. Empty slots are red. Press **>** again to return |

<sub>Source: UG p. 71–72, 74, 76</sub>

#### Drum tracks

On a track with a Drum Rack, the pads show the steps of one drum at a time.

1. Select a clip.
2. Press the key that plays the drum you want, such as D1 for a snare.
3. Press pads to add steps. Press them again to remove steps.

<sub>Source: UG p. 72–73</sub>

#### Melodic tracks

On any other MIDI track, the pads show every step that has notes. Add notes in either of two ways:

- Play a note or chord, then press a pad. The Launchkey remembers what you last played, so you can let go of the keys first.
- Hold a pad, then play the notes.

Press several pads together to fill several steps.

<sub>Source: UG p. 72, 74</sub>

#### Edit a step

Hold a step and turn an encoder:

| Encoder | Changes |
|---|---|
| 1 | Velocity. Hold several pads to change several notes |
| 2 | Length, in steps |
| 3 | Length, in tenths of a step |
| 4 | Nudge, from −20% to +70% |

A note can grow only until the next instance of the same note.

<sub>Source: UG p. 75</sub>

## Record button

In Session view it triggers Session Record. In Arrangement view it triggers Arrangement Record.

<sub>Source: UG p. 76</sub>

## Global scale

The Launchkey follows Live's scale. When you change the scale or open a set, the [chord modes](../play/chords.md) update to match.

<sub>Source: UG p. 77</sub>
