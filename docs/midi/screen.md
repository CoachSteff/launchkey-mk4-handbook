# Screen

Software can write text or graphics to the screen with SysEx messages to the DAW port. The messages here are for regular models. On the Mini, use `13h` instead of `14h`.

## How it works

- The **stationary display** is what you see by default.
- A **temporary display** appears on top when something happens, then disappears after the [Display Timeout](../hardware/settings.md#display-and-lights).

To show text:

1. [Configure](#configure-a-display) a target with a layout.
2. [Fill in](#set-text) its text fields.
3. Trigger it by configuring the target again with `7Fh`.

<sub>Source: PRG p. 17–19</sub>

## Configure a display

```text
F0h 00h 20h 29h 02h 14h 04h <target> <config> F7h
```

### Targets

| Target | Dec | What it is |
|---|---|---|
| `05h`–`0Dh` | 5–13 | Temporary display for faders 1–9 |
| `15h`–`1Ch` | 21–28 | Temporary display for encoders 1–8 |
| `20h` | 32 | Stationary display |
| `21h` | 33 | Global temporary display |
| `22h` | 34 | Name of the DAW pad mode |
| `23h` | 35 | Name of the DAW Drum pad mode |
| `24h` | 36 | Name of the Mixer encoder mode |
| `25h` | 37 | Name of the Plugin encoder mode |
| `26h` | 38 | Name of the Sends encoder mode |
| `27h` | 39 | Name of the Transport encoder mode |
| `28h` | 40 | Name of the Volume fader mode |

For the names, set field 0. Leave it empty to use the default name.

<sub>Source: PRG p. 17–18</sub>

### Config byte

| Bits | Meaning | Default |
|---|---|---|
| 6 | Show the temporary display when the value changes | On |
| 5 | Show it on touch, which means **Shift** + turn | On |
| 0–4 | Layout: 0 cancels, 1–30 selects a layout, 31 triggers | |

Two values are special: `00h` cancels the display and `7Fh` shows it with its current contents.

| Layout | Shows | Fields |
|---|---|---|
| 1 | Two lines: name and text value | 0 name, 1 value |
| 2 | Three lines: title, name and text value | 0 title, 1 name, 2 value |
| 3 | A title and eight names, useful for labelling encoders | 0 title, 1–8 names |
| 4 (default) | Two lines: name and numeric value | 0 name |

For example, layout 2 with both automatic options on is `40h + 20h + 02h = 62h`.

> [!NOTE]
> Targets `22h` to `28h` ignore the layout, but it must not be 0, because 0 still cancels the display.

<sub>Source: PRG p. 18</sub>

## Set text

```text
F0h 00h 20h 29h 02h 14h 06h <target> <field> <text…> F7h
```

Text is ASCII from `20h` to `7Eh`, plus four symbols:

| Code | Symbol |
|---|---|
| `1Bh` | Empty box |
| `1Ch` | Filled box |
| `1Dh` | Flat sign (♭) |
| `1Eh` | Heart |

Do not use other control characters: Novation may change what they do.

<sub>Source: PRG p. 19</sub>

### Example: a temporary message

This should show "Hello" above "World" on the global temporary display:

```text
F0 00 20 29 02 14 04 21 61 F7                 configure target 21h: layout 1, both options on
F0 00 20 29 02 14 06 21 00 48 65 6C 6C 6F F7  field 0: Hello
F0 00 20 29 02 14 06 21 01 57 6F 72 6C 64 F7  field 1: World
F0 00 20 29 02 14 04 21 7F F7                 trigger
```

It was derived from the rules above and has not been tested on hardware.

## Bitmap

```text
F0h 00h 20h 29h 02h 14h 09h <target> <1216 bytes> F7h
```

> [!CAUTION]
> The guide prints this message with `7Fh` as the last byte and no `F7h`. Every SysEx message must end with `F7h`, so the version above replaces it. That is an interpretation; see the [errata](../reference/errata.md).

- The target is `20h` (stationary) or `21h` (global temporary). Others do nothing.
- The image is 128 × 64 pixels, sent as 64 rows of 19 bytes.
- Each byte holds seven pixels, with the highest bit on the left. The last five bits of each row are unused.

When the Launchkey is ready for another image, it replies with `F0h 00h 20h 29h 02h 14h 09h 7Fh` as printed in the guide. Wait for this reply between frames of an animation. The Launchkey stores one bitmap at a time.

To remove the image, cancel the display or trigger the normal one, whose contents are kept.

<sub>Source: PRG p. 20</sub>

This Python function packs an image into the 1216 bytes:

```python
def pack_bitmap(pixels):
    """pixels: 64 rows of 128 truthy or falsy values. Returns 1216 seven-bit bytes."""
    data = bytearray()
    for row in pixels:
        bits = [1 if p else 0 for p in row] + [0] * 5  # 133 bits = 19 * 7
        for i in range(0, 133, 7):
            data.append(int("".join(map(str, bits[i:i + 7])), 2))
    return bytes(data)
```
