"""Generate the original SVG diagrams in docs/assets. Standard library only.

    python scripts/make_diagrams.py
"""
from html import escape
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "docs" / "assets"
BG, CTRL, LINE, TEXT, DIM, HOT = "#1b1d21", "#2b2e34", "#4a4f58", "#f2f4f7", "#a9b0bb", "#5fe0cf"
FONT = "font-family='-apple-system,Segoe UI,Helvetica,Arial,sans-serif'"


def rect(x, y, w, h, fill=CTRL, stroke=LINE, r=5):
    return f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='{r}' fill='{fill}' stroke='{stroke}'/>"


def text(x, y, s, size=13, fill=TEXT, weight=400, anchor="middle"):
    return (f"<text x='{x}' y='{y}' font-size='{size}' fill='{fill}' font-weight='{weight}' "
            f"text-anchor='{anchor}' {FONT}>{escape(str(s))}</text>")


def save(name, w, h, title, body):
    svg = (f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 {w} {h}' role='img' aria-label='{escape(title, quote=True)}'>"
           f"<title>{escape(title)}</title>{rect(0, 0, w, h, BG, BG, 12)}{''.join(body)}</svg>\n")
    (OUT / name).write_text(svg, encoding="utf-8")


def button(x, y, w, h, label, value, values):
    """A panel button. With `values`, show its number (or grey it out when it has none)."""
    if not values:
        return rect(x, y, w, h) + text(x + w / 2, y + h / 2 + 4, label, 11)
    if value is None:
        return rect(x, y, w, h) + text(x + w / 2, y + h / 2 + 4, label, 10, "#7d8490")
    return (rect(x, y, w, h, stroke=HOT) + text(x + w / 2, y + h / 2 + 1, value, 15, HOT, 700)
            + text(x + w / 2, y + h - 5, label, 9, DIM))


def panel(name, title, v=None, zones=False):
    v = v or {}
    on = bool(v)
    b = []
    for x, lab in ((25, "Pitch"), (75, "Mod")):
        b += [rect(x, 45, 34, 130, r=14), text(x + 17, 195, lab, 11, DIM)]
    b += [button(130, 45, 44, 50, "Oct +", None, on), button(130, 125, 44, 50, "Oct −", None, on)]
    for i in range(9):
        x = 200 + i * 45
        b += [f"<line x1='{x+18}' y1='50' x2='{x+18}' y2='170' stroke='{LINE}' stroke-width='4'/>",
              rect(x + 2, 95, 32, 22, stroke=HOT if on and "fader" in v else LINE)]
        if "fader" in v:
            b.append(text(x + 18, 111, v["fader"][i], 13, HOT, 700))
        fb = v["fbtn"][i] if "fbtn" in v else None
        lab = "Arm/Sel" if i == 8 else str(i + 1)
        b.append(button(x, 215, 38, 40, lab, fb, on))
    b += [rect(630, 45, 130, 50, "#000"), text(695, 75, "Screen", 11, DIM)]
    grid = [("Shift", 630, 100, 62, 34, "shift"), ("Settings", 698, 100, 62, 34, None),
            ("< Track", 630, 140, 62, 34, "tl"), ("Track >", 698, 140, 62, 34, "tr"),
            ("Scale", 630, 180, 62, 34, None), ("Chord Map", 698, 180, 62, 34, None),
            ("Arp", 630, 220, 62, 34, None), ("Fixed Ch.", 698, 220, 62, 34, None),
            ("Pad ▲", 785, 125, 42, 62, "pu"), ("Pad ▼", 785, 193, 42, 62, "pd"),
            (">", 1262, 125, 48, 62, "scene"), ("Function", 1262, 193, 48, 62, "func"),
            ("Enc ▲", 1262, 45, 48, 34, "eu"), ("Enc ▼", 1262, 83, 48, 34, "ed"),
            ("Capture", 1335, 85, 62, 38, "cap"), ("Undo", 1402, 85, 62, 38, "undo"),
            ("Quantise", 1335, 128, 62, 38, "quant"), ("Metro", 1402, 128, 62, 38, "metro"),
            ("Stop", 1335, 174, 62, 38, "stop"), ("Loop", 1402, 174, 62, 38, "loop"),
            ("Play", 1335, 217, 62, 38, "play"), ("Record", 1402, 217, 62, 38, "rec")]
    for lab, x, y, w, h, key in grid:
        b.append(button(x, y, w, h, lab, v.get(key), on))
    for i in range(8):
        cx = 862 + i * 52
        b.append(f"<circle cx='{cx}' cy='80' r='20' fill='{CTRL}' stroke='{HOT if 'enc' in v else LINE}'/>")
        b.append(text(cx, 85, v["enc"][i] if "enc" in v else i + 1, 13, HOT if "enc" in v else TEXT, 700 if "enc" in v else 400))
        for row in (0, 1):
            n = i + row * 8
            has = "pads" in v
            b += [rect(cx - 23, 125 + row * 68, 46, 62, stroke=HOT if has else LINE),
                  text(cx, 161 + row * 68, v["pads"][n] if has else n + 1, 14, HOT if has else TEXT, 700 if has else 400)]
    if zones:
        for n, x, y in ((1, 67, 26), (2, 152, 26), (3, 398, 26), (4, 695, 26), (5, 612, 197), (6, 1044, 26), (7, 1286, 26),
                        (8, 1400, 66), (9, 806, 105), (10, 1044, 275), (11, 1286, 275), (12, 1400, 275)):
            b += [f"<circle cx='{x}' cy='{y}' r='12' fill='{HOT}'/>", text(x, y + 5, n, 13, "#06231f", 700)]
    save(name, 1490, 295, title, b)


def pads(name, title, cells, w=112, h=62):
    """cells: 16 tuples (line 1, line 2, fill), pad 1 first (top left)."""
    b = []
    for n, (a, c, fill) in enumerate(cells):
        x, y = 16 + (n % 8) * (w + 8), 16 + (n // 8) * (h + 8)
        b += [rect(x, y, w, h, fill), text(x + w / 2, y + 28, a, 14, TEXT, 700), text(x + w / 2, y + 47, c, 12, "#dfe4ea")]
    save(name, 24 + 8 * (w + 8), 24 + 2 * (h + 8), title, b)


# Colours read from the palette figure on page 15 of the Programmer's Reference Guide.
PALETTE = """616161 b3b3b3 dddddd ffffff ffb3b3 ff6161 dd6161 b36161 fff3d5 ffb361 dd8c61 b37661 ffeea1 ffff61 dddd61 b3b361
ddffa1 c2ff61 a1dd61 81b361 c2ffb3 61ff61 61dd61 61b361 c2ffc2 61ff8c 61dd76 61b36b c2ffcc 61ffcc 61dda1 61b381
c2fff3 61ffe9 61ddc2 61b396 c2f3ff 61eeff 61c7dd 61a1b3 c2ddff 61c7ff 61a1dd 6181b3 a18cff 6161ff 6161dd 6161b3
ccb3ff a161ff 8161dd 7661b3 ffb3ff ff61ff dd61dd b361b3 ffb3d5 ff61c2 dd61a1 b3618c ff7661 e9b361 ddc261 a1a161
61b361 61b38c 618cd5 6161ff 61b3b3 8c61f3 ccb3c2 8c7681 ff6161 f3ffa1 eefc61 ccff61 76dd61 61ffcc 61e9ff 61a1ff
8c61ff cc61fc ee8cdd a17661 ffa161 ddf961 d5ff8c 61ff61 b3ffa1 ccfcd5 b3fff6 cce4ff a1c2f6 d5c2f9 f98cff ff61cc
ffc261 f3ee61 e4ff61 ddcc61 b3a161 61ba76 76c28c 8181a1 818ccc ccaa81 dd6161 f9b3a1 f9ba76 fff38c e9f9a1 d5ee76
8181a1 f9f9d5 ddfce4 e9e9ff e4d5ff b3b3b3 d5d5d5 f9ffff e96161 aa6161 81f661 61b361 f3ee61 b3a161 eec261 c27661""".split()


def palette():
    assert len(PALETTE) == 128
    b = []
    for n, c in enumerate(PALETTE):
        x, y = 12 + (n % 16) * 60, 12 + (n // 16) * 48
        b += [rect(x, y, 56, 44, f"#{c}", "none", 4), text(x + 28, y + 20, n, 15, "#000", 700),
              text(x + 28, y + 36, f"{n:02X}h", 11, "#222")]
    save("palette.svg", 980, 404, "Launchkey MK4 colour palette, index 0 to 127", b)


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    panel("panel-overview.svg", "Launchkey MK4 49 front panel, numbered areas", zones=True)
    panel("midi-daw-mode.svg", "DAW mode: CC numbers for controls and note numbers for pads (decimal)", dict(
        fader=range(5, 14), fbtn=range(37, 46), enc=range(21, 29), pads=[*range(96, 104), *range(112, 120)],
        shift=63, tl=103, tr=102, pu=106, pd=107, scene=104, func=105, eu=51, ed=52,
        cap=74, undo=77, quant=75, metro=76, stop=116, loop=118, play=115, rec=117))
    panel("midi-standalone.svg", "Standalone mode: CC numbers on channel 16 (decimal)", dict(
        tl=103, tr=102, cap=74, undo=77, quant=75, metro=76, loop=118, rec=117, stop="Stop*", play="Start*"))
    P, B, T, O, G = "#7a2f63", "#24518f", "#1f6f68", "#8a5a12", "#2b2e34"
    enc = ["Plugin", "Mixer", "Sends", "Transport", "Custom 1", "Custom 2", "Custom 3", "Custom 4"]
    pad = ["DAW", "Drum", "User Chord", "Arp Pattern", "Custom 1", "Custom 2", "Custom 3", "Custom 4"]
    pads("pads-shift.svg", "Shift plus pad: encoder modes on the top row, pad modes on the bottom row",
         [(m, f"Encoders · pad {i}", P) for i, m in enumerate(enc, 1)] + [(m, f"Pads · pad {i}", B) for i, m in enumerate(pad, 9)])
    note = ["C", "C♯", "D", "D♯", "E", "F", "F♯", "G", "G♯", "A", "A♯", "B"]
    nums = [40, 41, 42, 43, 48, 49, 50, 51, 36, 37, 38, 39, 44, 45, 46, 47]
    pads("pads-drum.svg", "Drum mode default notes", [(f"{note[n % 12]}{n // 12 - 2}", f"note {n} · {n:02X}h", T) for n in nums])
    perf = {6: "Manual Arp Up", 7: "Inversion Up", 8: "Bass + Chord", 14: "Manual Arp Dn", 15: "Inversion Dn", 16: "Left + Right"}
    pads("pads-chord-map.svg", "Chord Map pad layout", [
        (perf[n], f"hold · pad {n}", O) if n in perf else ("–", f"pad {n}", G) if n in (5, 13)
        else ("Chord", f"pad {n}", B) for n in range(1, 17)])
    palette()
    print(*sorted(p.name for p in OUT.glob("*.svg")), sep="\n")
