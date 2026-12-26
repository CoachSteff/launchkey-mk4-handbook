# Troubleshooting

| Symptom | Likely cause | What to do |
|---|---|---|
| Features are missing or behave oddly | Old firmware | [Update in Components](setup.md#update-the-firmware) |
| All lights are off, but keys still send MIDI | Standby mode | Press **Shift** or **Settings**. See [Standby](../hardware/shortcuts.md#standby) |
| Some keys at the far left or right are silent | Octave or transpose moved them outside the 128 MIDI notes | Press **Octave +** and **Octave −** together to reset the octave |
| A key plays the wrong note | Transpose or Scale mode is on | Check both. See [Keyboard](../play/keyboard.md#transpose) and [Scale mode](../play/scales.md) |
| Some keys play nothing | Scale mode is set to *Filter out of Scale* | Pick another behaviour with encoder 3, or turn Scale off |
| One key plays a whole chord | Fixed Chord is on | Press **Fixed Chord** |
| Notes keep repeating | Arp or Arp Latch is on | Press **Arp**, or **Shift + Arp** to unlatch |
| Left and right halves play different sounds | Split mode is on | **Shift + Fader button 6** for Part A only |
| Chord pads play no sound, or another sound | Chord modes use MIDI channel 3 by default | Change **Chords Channel** in [Settings](../hardware/settings.md) |
| Drum pads play no sound, or another sound | Drum mode uses MIDI channel 10 by default | Change **Drums Channel** in [Settings](../hardware/settings.md) |
| The arp ignores encoder 1 | It is following incoming MIDI clock | Stop the clock at its source, or set the tempo there |
| The arp ignores half the keyboard | Only one part feeds the arp | Change **Arp Note Source** in [Settings](../hardware/settings.md) |
| Plugin, Mixer, Sends or Transport pads stay unlit | No supported DAW is connected | Open and set up your DAW. See [Common controls](../daw/common.md) |
| Keys play in Logic Pro, but knobs, faders and pads do nothing there | Logic Pro uses the MIDI ports instead of the DAW ports | [Check the ports](logic-pro.md#check-the-ports) |
| It stops controlling one app after you quit another | Both apps were open, and the one you quit ended DAW mode | Quit and reopen the app you are using. See [Use it with both](logic-pro.md#use-it-with-both-logic-pro-and-garageband) |
| A value jumps when you touch a fader | Fader Pickup Type is *Jump* | Set it to *Pickup* in [Settings](../hardware/settings.md) |
| A fader does nothing at first | Fader Pickup Type is *Pickup*, or Logic Pro's own **Pickup mode** is on | Move the fader through the parameter's current value |
| The screen says "No Control" | Nothing is assigned to that fader button | Assign it in Components |
| The screen says "No Markers" | The project has no markers | Add markers in your DAW |
| A USB drive appears each time you connect | Easy Start is on | [Turn it off in the bootloader](setup.md#check-the-firmware-version-or-turn-off-the-usb-drive) |
| It misbehaves after a static shock | Electrostatic discharge | Unplug the USB cable and plug it back in |

<sub>Compiled from UG p. 6, 13, 15, 17, 27–30, 41–44, 51, 57, 104; PRG p. 4; hardware tests</sub>

## Get help from Novation

- Getting started: [novationmusic.com/get-started](https://novationmusic.com/get-started)
- Help Centre and support team: [support.novationmusic.com](https://support.novationmusic.com)

<sub>Source: UG p. 8, 103</sub>
