"""Write docs/downloads/play-along.mid: an original eight-bar backing track in C major.

Am-F-C-G, twice, so every white key fits. Standard library only.
"""
import struct
from pathlib import Path

PPQ, BPM = 480, 88
BAR, BEAT, E8 = PPQ * 4, PPQ, PPQ // 2
# chord: bass note, then a close voicing around middle C
CHORDS = [(33, (57, 60, 64)), (29, (57, 60, 65)), (36, (55, 60, 64)), (31, (55, 59, 62))] * 2


def drums():
    for bar in range(8):
        t = bar * BAR
        for beat in ((0, 2.5) if bar % 2 == 0 else (0, 1.5, 2.5)):
            yield t + int(beat * BEAT), 60, 36, 88
        yield t + BEAT, 60, 38, 80
        fill = bar == 7
        if not fill:
            yield t + 3 * BEAT, 60, 38, 82
        for i in range(6 if fill else 8):
            yield t + i * E8, 60, 42, 58 if i % 2 == 0 else 42
        if fill:  # snare, snare, tom, tom leads back to bar 1
            for i, note in enumerate((38, 38, 48, 45)):
                yield t + 3 * BEAT + i * (PPQ // 4), 60, note, 70 + 5 * i


def bass():
    for bar, (root, _) in enumerate(CHORDS):
        t = bar * BAR
        yield t, int(1.4 * BEAT), root, 84
        yield t + int(1.5 * BEAT), int(0.4 * BEAT), root, 72
        yield t + int(2.5 * BEAT), int(1.3 * BEAT), root, 78


def chords():
    for bar, (_, notes) in enumerate(CHORDS):
        for start, length, vel in ((0, 2.4, 62), (2.5, 1.4, 54)):
            for note in notes:
                yield bar * BAR + int(start * BEAT), int(length * BEAT), note, vel


def varlen(n):
    out = [n & 0x7F]
    while n := n >> 7:
        out.insert(0, n & 0x7F | 0x80)
    return bytes(out)


def chunk(events, name, end):
    """events: (tick, order, message bytes); returns one MTrk chunk."""
    data, now = b"\x00\xff\x03" + varlen(len(name)) + name.encode(), 0
    for tick, _, msg in sorted(events):
        data += varlen(tick - now) + msg
        now = tick
    data += varlen(end - now) + b"\xff\x2f\x00"
    return b"MTrk" + struct.pack(">I", len(data)) + data


def notes(part, ch):
    for start, length, note, vel in part:
        yield start, 1, bytes((0x90 | ch, note, vel))
        yield start + length, 0, bytes((0x80 | ch, note, 0))


def main():
    end = 8 * BAR
    meta = [(0, 0, b"\xff\x51\x03" + (60_000_000 // BPM).to_bytes(3, "big")),
            (0, 0, b"\xff\x58\x04\x04\x02\x18\x08"), (0, 0, b"\xff\x59\x02\x00\x00")]
    tracks = [chunk(meta, "Play along", end), chunk(notes(drums(), 9), "Drums", end),
              chunk(notes(bass(), 1), "Bass", end), chunk(notes(chords(), 2), "Chords", end)]
    out = Path(__file__).resolve().parent.parent / "docs" / "downloads" / "play-along.mid"
    out.write_bytes(b"MThd" + struct.pack(">IHHH", 6, 1, len(tracks), PPQ) + b"".join(tracks))
    print(out, out.stat().st_size, "bytes")


if __name__ == "__main__":
    main()
