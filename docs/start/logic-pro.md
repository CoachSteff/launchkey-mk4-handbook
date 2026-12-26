# Set up Logic Pro

How to connect the Launchkey to Logic Pro for Mac, and how to use it with [GarageBand](garageband.md) on the same Mac. For what each control does afterwards, see [Logic Pro controls](../daw/logic-pro.md).

> [!NOTE]
> The User Guide does not cover this setup. The steps combine a search summary of [Novation's setup article](https://support.novationmusic.com/hc/en-gb/articles/17051149371026), which could not be opened directly, with Apple's Logic Pro guide and a check on a Launchkey MK4 49 with script 3.0.0 and Logic Pro 13.0.1. Novation asks for Logic Pro 10.8.1 or later.

## Install

If you already installed the script for GarageBand, skip steps 2 and 3: both apps use the same one.

1. [Update the firmware](setup.md#update-the-firmware) in Components.
2. Quit Logic Pro.
3. Run Novation's installer, **Novation Launchkey MK4 Logic Controller Scripts**, from the [download page for the 49](https://downloads.focusrite.com/novation/launchkey-mk4/launchkey-mk4-49). See [which version](garageband.md#which-script-version).
4. Connect the Launchkey, open Logic Pro and click **Auto Assign** if it asks.
5. Check the ports, as described below.

<sub>Source: search summary of Novation support article 17051149371026; [Apple: automatic assignment](https://support.apple.com/guide/logicpro/automatic-assignment-for-usb-midi-controllers-ctlsbfee6d57/mac)</sub>

## Check the ports

> [!IMPORTANT]
> The Launchkey has two pairs of ports, and Logic Pro can pick the wrong pair. In our test the keyboard was listed as a control surface but set to the **MIDI** ports. The script needs the **DAW** ports.

1. Choose **Logic Pro > Control Surfaces > Setup**.
2. Click the picture of the Launchkey.
3. Set the two ports on the left:

    | Setting | Choose |
    |---|---|
    | **Output Port** | Launchkey MK4 49 **DAW In** |
    | **Input Port** | Launchkey MK4 49 **DAW Out** |

4. Choose **Logic Pro > Control Surfaces > Rebuild Defaults**. This starts the connection again. In our test the picture then changed to a generic keyboard, while the name and the ports stayed right.

The names look reversed because they are written from the keyboard's side: what Logic sends *out* goes *in* to the Launchkey.

If there is no picture of the Launchkey, choose **New > Install**, select **Launchkey MK4 49**, click **Add** and set the ports.

<sub>Source: hardware test, 26 December 2026; [Apple: add a control surface](https://support.apple.com/guide/logicpro/add-a-control-surface-to-logic-pro-for-mac-ctls718ddc0e/mac)</sub>

## Check that it works

- The Launchkey's screen shows "Logic Pro".
- While you hold **Shift**, the pads for Plugin, Mixer, Sends, Transport and DAW light up.
- The keyboard starts with the encoders in Plugin mode, the pads in DAW mode and the faders in Volume mode.

In our test, the Launchkey reported those three modes right after the ports were corrected.

If it still does not respond, look in **Logic Pro > Settings**:

| Where | What it should say |
|---|---|
| **Control Surfaces > MIDI Controllers** | **Auto** is ticked for the Launchkey MK4 49 |
| **MIDI > Inputs** | **Launchkey MK4 49 MIDI Out** is ticked. Without it, the keys play nothing |

Also check that **Logic Pro > Control Surfaces > Bypass All Control Surfaces** is off.

<sub>Source: search summary of Novation support article 17051149371026; UG p. 53; hardware test, 26 December 2026; [Apple: MIDI inputs](https://support.apple.com/guide/logicpro/inputs-settings-lgcp418a5bbb/mac)</sub>

## Play drums on the pads and another sound on the keys

The keys send on MIDI channel 1 and the pads in Drum mode on channel 10. In Logic Pro, each software instrument track can listen to one channel only, so the two can play different tracks at once. GarageBand has no such track setting.

1. Create a software instrument track for the keys, such as a piano, and one for the drums.
2. Select the piano track. In the **Track inspector** (press **I**, then open **Track** below **Region**), set **MIDI In Channel** to **1**.
3. Select the drum track and set **MIDI In Channel** to **10**.
4. Click the **R** button on both tracks, so that both turn red. Logic Pro does not save this with the project, so repeat it after you reopen.
5. Hold **Shift** and press **pad 10** for Drum mode, then play.

Set **MIDI In Channel** back to **All** when you want a track to respond to everything again. The [chord modes](../play/chords.md) use channel 3, so a track set to channel 1 ignores them.

In our test the keys played a bass track and the pads a drum track, without selecting a different track in between.

<sub>Source: hardware test, 26 December 2026; UG p. 24, 51; [Apple: track parameters](https://support.apple.com/guide/logicpro/edit-track-parameters-lgcpfe5986f5/mac) and [recording on several tracks](https://support.apple.com/guide/logicpro/record-to-multiple-software-instrument-tracks-lgcpb1947379/mac)</sub>

## Use it with both Logic Pro and GarageBand

One installation of the script serves both apps, and you do not need to change anything on the keyboard when you switch. The screen shows the name of the app that is in control.

> [!TIP]
> Quit one app before you open the other. Each app switches the Launchkey into DAW mode when it opens and out of it when it quits, so with both open the second can lose control when you close the first. If that happens, quit and reopen the app you are using.

| | GarageBand | Logic Pro |
|---|---|---|
| Where to check the connection | **Settings > Audio/MIDI > MIDI Controller** | **Control Surfaces > Setup**, both ports on DAW |
| Smart Controls on the encoders | One page of eight tested | Two pages of eight |
| **Function** button | No visible effect | Switches the pads to Live Loops and back |
| **Capture MIDI** | No visible effect in two tries | Flashback Capture |
| Sends | No visible effect on encoder 1 | One page per send slot |
| Keys and pads on different tracks | Not possible with track settings | Possible with **MIDI In Channel** |
| Faders, transport, track buttons, select, arm, solo and mute | The same in both | The same in both |

The GarageBand column comes from [hardware tests](garageband.md#control-chart). The Logic Pro column comes from the User Guide, Apple's guide and Novation's script 3.0.0. Smart Controls, **Capture MIDI**, the separate tracks and several other controls were also [tried on the hardware](../daw/logic-pro.md#what-was-tested). Sends and Live Loops were not.

## Related

- [Start projects for Logic Pro](logic-pro-projects.md), with this already set up
- [Logic Pro controls](../daw/logic-pro.md)
- [GarageBand](garageband.md)
- [Troubleshooting](troubleshooting.md)
