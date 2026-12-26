# Start projects

Ready-made projects for someone who has never used GarageBand or Logic Pro, or played an instrument. Each one opens with a sound selected, so you can press a key and hear something.

There are five for GarageBand and six for Logic Pro.

## Install them

You need a Mac with GarageBand, Logic Pro or both. First connect the keyboard and set it up for your app: [GarageBand](garageband.md#deeper-control-with-novations-script) or [Logic Pro](logic-pro.md). The projects do not include Novation's script, which makes the buttons, knobs and faders work.

### With one command

Open **Terminal** (in **Applications > Utilities**), paste this line and press **Return**:

```bash
curl -fsSL https://coachsteff.github.io/launchkey-mk4-handbook/downloads/install.sh | bash
```

It does three things:

- It puts the projects in **Music > GarageBand > Launchkey** and **Music > Logic > Launchkey**, for the apps it finds. It keeps any project that is already there.
- If you have GarageBand, it makes six sound files for the project *5 Just Play* in `/Users/Shared/Library/Audio/Sounds/Banks` (12 MB).
- It tells you what it added.

It needs no password and changes no settings. You can [read the script](../downloads/install.sh) first.

### By hand

1. [Download the projects](../downloads/launchkey-start-projects.zip) (zip, 3.8 MB) and double-click the file to unpack it.
2. Move the projects for your app to **Music > GarageBand** or **Music > Logic**.

This way, *5 Just Play* for GarageBand does not get its sounds. The other projects do not need the extra files.

## The projects

| Project | What it is for | GarageBand | Logic Pro |
|---|---|---|---|
| **1 Piano** | Open it and play | Yes | Yes |
| **2 Drums** | Two drum kits for the pads | Yes | Yes |
| **3 Fun Sounds** | Marimba, electric piano, strings, synthesizer and big drums | Yes | Yes |
| **4 My First Song** | Empty tracks to record on, one after the other: drums, bass, piano and strings | Yes | Yes |
| **5 Just Play** | Keys and drum pads at the same time | Yes | Yes |
| **6 Play Along** | An eight-bar song that repeats while you play over it | No | Yes |

Turn your headphones down before you play the first note. Then follow [Your first music](first-music.md).

They were made with GarageBand 10.4.15 and Logic Pro 13.0.1, and an older version may refuse to open them. They contain no audio. They use sounds that Apple supplies, and the app may offer to download one that your Mac does not have yet.

The Logic Pro projects also exist with [Dutch names](../downloads/logic-pro-start-projects.zip) (zip, 2.4 MB).

<sub>Source: installation test and check of every project in GarageBand 10.4.15 and Logic Pro 13.0.1, 26 December 2026</sub>

## How "5 Just Play" splits the keys and pads

The keys send on MIDI channel 1 and the pads, in Drum mode, on channel 10. The two apps need a different approach. In our tests on a Launchkey MK4 49, both versions played the drums on the pads and another instrument on the keys.

### Logic Pro

The drum track listens to channel 10 and the others to channel 1, as described under [Play drums on the pads and another sound on the keys](logic-pro.md#play-drums-on-the-pads-and-another-sound-on-the-keys). The drum track also has its **I** button (input monitoring) on, so that it stays live while another track is selected. *6 Play Along* works the same way.

Logic Pro saves the **I** button with a project. It does not save the **R** button: in our check, tracks that were armed came back unarmed when the project was opened again.

Because the other tracks listen to channel 1, they ignore the [chord modes](../play/chords.md), which use channel 3. Use projects 1 to 4 for those.

### GarageBand

GarageBand sends everything to the selected track, so each track has to play both parts itself. The tracks use Apple's **DLSMusicDevice**, which plays drums on channel 10 and an instrument on the other channels. That instrument is normally always a piano.

The installer therefore copies the sound bank that comes with macOS six times and changes up to eight bytes in five of the copies, so that the keys play another instrument at a suitable volume. The sounds belong to Apple and Roland, so they are made on your own Mac and are not in the download.

If your version of macOS has a different sound bank, the installer says so and skips this step.

<sub>Source: UG p. 24, 51; hardware test and check in both apps, 26 December 2026</sub>

## The play-along song

The song in *6 Play Along* is original and comes from `scripts/make_play_along.py`. You can also use it in another app as a [MIDI file](../downloads/play-along.mid).

## Start again or remove them

- **A fresh copy of one project:** move your version to another folder, or give it another name. Then run the installer again.
- **Remove everything:** delete the two **Launchkey** folders in **Music**. Then choose **Go > Go to Folder** in Finder, enter `/Users/Shared/Library/Audio/Sounds/Banks`, and delete the six files whose names start with **Launchkey**.

## Related

- [Your first music](first-music.md)
- [GarageBand](garageband.md) and [Logic Pro](logic-pro.md)
- [Troubleshooting](troubleshooting.md)
