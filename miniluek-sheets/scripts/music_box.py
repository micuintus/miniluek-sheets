"""An optional tap-and-clap waltz for Nia, sheet 07. Requires NumPy, no samples."""

import argparse
import wave

import numpy as np

from moon_book import turns

RATE = 44100
BEAT = 60 / 84
START = 0.45
# Bass, two harp voices, low and high chimes for each three-beat call.
CHORDS = [
    (39, 55, 62, 67, 74),
    (34, 53, 62, 65, 74),
    (36, 55, 63, 67, 75),
    (32, 55, 60, 68, 72),
    (41, 56, 63, 65, 72),
    (34, 56, 62, 65, 74),
]
CODA = [
    (39, 55, 62),
    (43, 58, 65),
    (32, 55, 60),
    (36, 55, 63),
    (41, 56, 63),
    (34, 56, 62),
    (39, 55, 62),
    (39, 55, 60),
]
MELODY = [
    (0, 67),
    (1, 67),
    (2, 74),
    (3, 77),
    (4.5, 75),
    (5, 74),
    (6, 72),
    (7, 68),
    (8, 72),
    (9, 75),
    (11, 67),
    (12, 68),
    (13, 67),
    (14, 65),
    (15, 62),
    (16, 65),
    (17, 74),
    (18, 75),
    (20, 70),
    (21, 63),
]


def waltz(again=False):
    rng = np.random.default_rng(7)
    track = np.zeros((int((START + BEAT * 63 + 4) * RATE), 2))

    def put(beat, signal, pan):
        start = round((START + beat * BEAT) * RATE)
        track[start : start + len(signal)] += signal[:, None] * np.sqrt([1 - pan, 1 + pan])

    def pluck(beat, pitch, volume, pan=0, bell=False):
        t = np.arange(2 * RATE) / RATE
        phase = 2 * np.pi * 440 * 2 ** ((pitch - 69) / 12) * t
        partials = (
            [(1, 1, 0.53), (2.002, 0.22, 0.31), (5.421, 0.15, 0.12)]
            if bell
            else [(1, 0.77, 0.39), (2, 0.44, 0.23), (3, 0.19, 0.16), (4, 0.11, 0.13)]
        )
        voice = sum(gain * np.sin(phase * ratio) * np.exp(-t / decay) for ratio, gain, decay in partials)
        envelope = (1 - np.exp(-t / 0.003)) * np.minimum(1, (2 - t) * 10)
        put(beat, volume * voice * envelope, pan)

    def gesture(beat, clap, volume):
        t = np.arange(round(0.25 * RATE)) / RATE
        if clap:
            noise = rng.normal(size=len(t))
            bursts = sum(np.where(t >= on, np.exp(-(t - on) / 0.016), 0) for on in (0, 0.011, 0.023))
            sound = np.convolve(noise, [0.1, 0.2, 0.4, 0.2, 0.1], mode="same") * bursts * 0.37
        else:
            body = np.sin(2 * np.pi * (178 * t - 0.92 * np.exp(-t / 0.017)))
            sound = body * np.exp(-t / 0.054) + rng.normal(size=len(t)) * 0.25 * np.exp(-t / 0.013)
        put(beat, volume * sound * np.minimum(1, t / 0.001), 0)

    def harp(beat, chord, level):
        bass, mid, top = chord
        pluck(beat, bass, 0.34 * level, -0.12)
        for i in (1, 2):
            pluck(beat + i, mid, 0.115 * level, -0.48)
            pluck(beat + i + 0.018, top, 0.11 * level, 0.48)

    def swell(beat, pitch, volume):
        t = np.arange(round(5 * BEAT * RATE)) / RATE
        env = np.sin(np.pi * t / (5 * BEAT)) ** 2
        for side in (-1, 1):
            hz = 440 * 2 ** ((pitch - 69) / 12) + side * 0.45
            phase = 2 * np.pi * hz * t + 0.15 * np.sin(2 * np.pi * 4.8 * t + side)
            voice = sum(np.sin(k * phase) / k**1.65 for k in range(1, 8))
            put(beat - 0.8, voice * env * volume, side * 0.8)

    # A quiet bar after each call keeps time for the child's reply.
    for i, note in enumerate((75, 79, 82)):
        pluck(i, note, 0.13 - 0.012 * i, (i - 1) * 0.38, bell=True)
    for i, (q, chord) in enumerate(zip(turns("peter", "en", again), CHORDS)):
        bar = 3 + 6 * i
        harp(bar, chord[:3], 0.72)
        harp(bar + 3, chord[:3], 0.64)
        for j, symbol in enumerate(q.clue):
            high = symbol == "x"
            gesture(bar + j, high, 0.36)
            pluck(bar + j, chord[4 if high else 3], 0.26, 0.19 if high else -0.19, bell=True)

    for i, chord in enumerate(CODA):
        bar = 39 + 3 * i
        harp(bar, chord, 0.94 if i < 7 else 0.55)
        for note, level in zip(chord, (0.044, 0.032, 0.018)):
            swell(bar, note, level)
        if i < 6:
            pluck(bar + 0.49, chord[1], 0.089, -0.3)
            pluck(bar + 2.52, chord[2] + 12, 0.060, 0.34, bell=True)
    for t, note in MELODY:
        pluck(39 + t, note, 0.26 if t % 3 == 0 else 0.19, 0.12, bell=True)
    for i, note in enumerate((67, 70, 75, 79, 82, 87)):
        pluck(60 + i * 0.31 + 0.031 * i * i, note, 0.14 - 0.016 * i, -0.5 + 0.2 * i, bell=True)

    dry = track.copy()
    for seconds in (0.033, 0.049, 0.073, 0.109, 0.157, 0.241, 0.319):
        delay = round(seconds * RATE)
        track[delay:] += dry[:-delay, ::-1] * (0.107 * np.exp(-seconds / 0.25))
    return np.round(track * (26000 / np.max(np.abs(track)))).astype("<i2")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("-o", "--out", required=True, help="stereo WAV file")
    parser.add_argument("--again", action="store_true", help="use sheet 07b instead")
    args = parser.parse_args()
    with wave.open(args.out, "wb") as out:
        out.setparams((2, 2, RATE, 0, "NONE", "not compressed"))
        out.writeframes(waltz(args.again).tobytes())
