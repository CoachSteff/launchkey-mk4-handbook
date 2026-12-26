# Errata

Places where Novation's PDFs contradict themselves or look wrong, and what this handbook uses instead. Except where noted, these have not been tested on hardware yet.

## User Guide, version 3.0

| Page | What it says | Problem | This handbook uses |
|---|---|---|---|
| 12 | Shift + fader button **6** selects Custom 4 | Button 6 is also listed as Part A, and p. 25 gives Custom 4 to button 5 | Button 5 |
| 45 | Text: positive swing lengthens the gap before an even step, so it plays later | The diagram shows 1% to 80% moving even steps *earlier*, and negative values later | The text, with a warning |
| 45 | Text: swing runs from −79% to +79% | The diagram goes to ±80% | ±79% |
| 49, 51 | Accent adds 30 to the velocity (p. 49) | The Fixed Velocity setting "changes … the accent value in the arp gates" (p. 51) | +30, with a pointer here |
| 57 | Encoders 4 and 5 set the loop start and end | The table on p. 56 says 3 and 4. The text matches Ableton Live's layout (p. 67) | 3 and 4, except in Live. A hardware test in GarageBand with script 3.0.0 also gave 3 and 4 |
| 9, 13 | Press Shift to leave Standby (p. 9) | Press Shift or Settings (p. 13) | Either |
| 34, 37 | Inversion Down plays the first inversion down (p. 34) | It steps through all the inversions (p. 37) | It steps through them |
| 43, 47 | Mutate defaults to 0% (p. 43) | Its effect is listed by position, 0 to 127 (p. 47) | 0–127 |
| 63 | Shift + Play pauses or continues in every DAW | Script 3.0.0 for Logic Pro and GarageBand assigns nothing to it, and a test in GarageBand showed no effect | The User Guide's text, with a note on the [Logic Pro](../daw/logic-pro.md#buttons) and [GarageBand](../start/garageband.md#buttons) pages |
| 78, 85 | "See Mixer Encoder Mode" | This version has no such section | The short description on p. 55 |

## Programmer's Reference Guide

| Page | What it says | Problem | This handbook uses |
|---|---|---|---|
| 9 | Mini encoder buttons: 55 and 56 in decimal | The hexadecimal figure says `33h` and `34h`, which are 51 and 52, as on the regular models | 51 and 52 |
| 14 | Brightness uses a CC on channel 4 | The example, `93h 73h 7Fh`, is a *Note On* on channel 4. A CC would be `B3h 73h 7Fh` | Unresolved. Try `B3h` first |
| 16 | A pulsing LED goes between dark and full | The figure shows a minimum of 25% | 25% to 100% |
| 20 | The bitmap message and its reply end in `7Fh` | SysEx must end in `F7h` | `F7h` for the message. The reply is quoted as printed |
| 22 | `3Ch` is 6 in decimal | `3Ch` is 60, and it sits between 31 and 61 in the list | 60 |

If you test any of these, please update this page with your result and firmware version.
