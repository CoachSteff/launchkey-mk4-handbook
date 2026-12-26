# Other DAWs (HUI)

HUI is a MIDI protocol that lets a controller work with a DAW that has no dedicated script. It covers the basics: mixer, transport and track selection. The guide gives steps for Pro Tools, Reaper (partial HUI) and Studio One, and says that most other DAWs are similar.

> [!NOTE]
> HUI does not give you everything under [Common controls](common.md).

<sub>Source: UG p. 97–98</sub>

## Which port to choose

HUI always uses the Launchkey's **DAW** port. The **MIDI** port is for playing notes.

| | Receive from (input) | Send to (output) |
|---|---|---|
| macOS | Launchkey 49 **DAW Out** | Launchkey 49 **DAW In** |
| Windows | **MIDIIN2** (Launchkey 49 MIDI) | **MIDIOUT2** (Launchkey 49 MIDI) |

<sub>Source: UG p. 98–100</sub>

## Pro Tools

1. Open **Setup > Peripherals…** and select the **MIDI Controllers** tab.
2. Set **Type** to **HUI**.
3. Set **Receive From** and **Send To** to the ports above. Both are listed under **Predefined**.
4. Set **# Ch's** to **8** and click **OK**.

<sub>Source: UG p. 98</sub>

## Reaper

1. Open **Reaper > Settings…** (macOS) or **Options > Preferences…** (Windows).
2. Select **Control/OSC/web**, click **Add** and choose **HUI (partial)**.
3. Set **MIDI input** and **MIDI output** to the ports above. Windows lists them as MIDI IN 2 and MIDI OUT 2.
4. Click **OK** in both windows.

<sub>Source: UG p. 99</sub>

## Studio One

Add the Launchkey twice under **Studio One > Options > External Devices**.

**As a keyboard:**

1. Click **Add**, then **New Keyboard**.
2. Set **Receive From** and **Send To** to the Launchkey's MIDI ports (the first entries).
3. Turn on **Send MIDI Clock** and **Use MIDI Clock Start**, then click **OK**.

**As a controller:**

1. Click **Add**, then choose **Mackie > HUI**.
2. Set **Receive From** and **Send To** to the DAW ports (the second entries), then click **OK**.

<sub>Source: UG p. 99–100</sub>

## What you can control

This varies by DAW, but in general:

| Control | Function |
|---|---|
| Pads, DAW mode | Mute and solo |
| Encoders, Mixer mode | Pan |
| Encoders, Sends mode | Sends A–E. **Encoder ▲ / ▼** choose the send |
| **< Track / Track >** | Move by one track, or with **Shift** by eight |
| Faders 1–8 | Volume of the current bank |
| Fader 9 | Main output, in some DAWs |
| Fader buttons | Select and arm |
| Transport buttons | Transport |
| **Shift** + an encoder | Preview the value |

<sub>Source: UG p. 100</sub>
