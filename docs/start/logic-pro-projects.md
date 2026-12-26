# Start projects for Logic Pro

Six ready-made projects for someone who has never used Logic Pro or played an instrument. Each one opens with a sound selected, so you can press a key and hear something. [Set up Logic Pro](logic-pro.md) first.

**[Download the six projects](../downloads/logic-pro-start-projects.zip)** (zip, 2.4 MB)

1. Double-click the zip file to unpack it.
2. Move the projects to **Music > Logic**. Keep the zip as a spare copy.
3. Double-click a project. Turn your headphones down before you play the first note.

The project and track names are in Dutch. To change a track name, double-click it.

| Project | What it is for | Tracks |
|---|---|---|
| **1 Piano** | Open it and play | Piano |
| **2 Drums** | Two drum kits for the pads | Pop drums, electronic drums |
| **3 Leuke geluiden** (fun sounds) | Five sounds that differ a lot | Marimba, electric piano, strings, synthesizer, big drums |
| **4 Mijn eerste liedje** (my first song) | Empty tracks to record on, one after the other, at 91 BPM | Drums, bass, piano, strings |
| **5 Gewoon spelen** (just play) | Keys and drum pads at the same time | Drums, bass, piano, strings, electric piano, synthesizer |
| **6 Speel mee** (play along) | An eight-bar song that repeats while you play over it, at 88 BPM | The same six |

They were made with Logic Pro 13.0.1. The projects contain no audio: they use sounds that Apple supplies with Logic Pro, and Logic Pro may offer to download a sound that your Mac does not have yet.

## Play

- **Another sound:** press **Track >** or **< Track**.
- **Drums on the pads:** hold **Shift** and press **pad 10**. In projects 1 to 4, the pads play the selected track, so select a drum track first. In projects 5 and 6 they play the drums whichever track you select, except that the drum track itself does not respond to the keys.
- **Play along:** open project 6 and press **Play**. The chords are A minor, F, C and G, so every white key fits. Press **Stop** when you have had enough.
- **Record:** open project 4 and press **Record**. You hear four clicks first.
- **Start again:** close the project without saving, or unpack a fresh copy from the zip.

<sub>Source: UG p. 24, 51; [hardware test](../daw/logic-pro.md#what-was-tested), 26 December 2026</sub>

## How projects 5 and 6 split the keys and pads

They use the [separate channels for keys and pads](logic-pro.md#play-drums-on-the-pads-and-another-sound-on-the-keys): the drum track listens to channel 10 and the others to channel 1. The drum track also has its **I** button (input monitoring) on, so that it stays live while another track is selected.

Logic Pro saves the **I** button with a project. It does not save the **R** button: in our check, tracks that were armed came back unarmed when the project was opened again.

In our test of project 5 on the Launchkey, the keys played the piano and the pads played the drums.

Because the other tracks listen to channel 1, they ignore the [chord modes](../play/chords.md), which use channel 3. Use projects 1 to 4 for those.

<sub>Source: hardware test and check in Logic Pro 13.0.1, 26 December 2026; UG p. 24, 51</sub>

## The play-along song

The song in project 6 is original and comes from `scripts/make_play_along.py`. You can also use it in another app as a [MIDI file](../downloads/play-along.mid).

## Related

- [Logic Pro controls](../daw/logic-pro.md)
- [Scale mode](../play/scales.md)
- [Troubleshooting](troubleshooting.md)
