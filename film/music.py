import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt


def score(dest):
    sr = 48000
    out = np.zeros((sr * 1664 // 24, 2))
    r = np.random.default_rng(42)

    def play(b, n, v=0.12, typ="key", length=1, pan=0):
        a = int(sr * b * 2 / 3)
        t = np.arange(min(len(out) - a, int(sr * length))) / sr
        f = 440 * 2 ** ((n - 69) / 12)
        x = 2 * np.pi * t * f
        if typ == "key":
            sig = (
                np.sin(x + 0.38 * np.exp(-t * 11) * np.sin(x * 2.002))
                + 0.26 * np.sin(x * 2.007) * np.exp(-5 * t)
                + 0.13 * np.sin(x * 3) * np.exp(-4 * t)
            ) * np.exp(-2.85 * t / length)
        elif typ == "pluck":
            sig = (
                np.sin(x)
                + 0.29 * np.sin(x * 3.999) * np.exp(-13 * t)
                + 0.15 * np.sin(x * 9.2) * np.exp(-26 * t)
            ) * np.exp(-5 * t / length)
        elif typ == "bass":
            sig = (
                np.sin(x + 0.42 * np.exp(-t * 36))
                + 0.43 * np.sin(2 * x) * np.exp(-5 * t)
                + 0.24 * np.sin(3 * x) * np.exp(-8 * t)
            ) * np.exp(-2.8 * t / length)
        elif typ == "kick":
            sig = np.sin(t * 2 * np.pi * 51 + 4 * (1 - np.exp(-55 * t))) * np.exp(
                -13 * t
            )
        else:
            noise = r.normal(size=len(t))
            sig = sosfilt(
                butter(
                    2,
                    [3200 if typ == "hat" else 750, 12500 if typ == "hat" else 4300],
                    fs=sr,
                    btype="bandpass",
                    output="sos",
                ),
                noise,
            ) * np.exp(-5 * t / length)
        sig *= np.minimum(1, t / 0.004) * np.minimum(1, (len(t) / sr - t) / 0.03)
        out[a : a + len(t)] += (
            v * sig[:, None] * np.array([np.sqrt(1 - pan), np.sqrt(1 + pan)])
        )

    chords = [
        (38, [53, 57, 60, 64]),
        (43, [53, 57, 59, 64]),
        (36, [52, 55, 59, 62]),
        (41, [52, 55, 57, 60]),
        (35, [53, 57, 62, 64]),
        (40, [50, 56, 60, 64]),
        (33, [48, 55, 59, 64]),
        (33, [49, 55, 58, 64]),
    ]
    mel = [
        [76, 74, 72, 69],
        [71, 74, 76, 79],
        [79, 76, 74, 71],
        [69, 67, 64, 67],
        [65, 69, 72, 74],
        [76, 77, 76, 68],
        [69, 72, 76, 79],
        [76, 73, 70, 69],
    ]
    for bar in range(25):
        b = 4 * bar
        k = bar % 8
        if bar == 23:
            k = 0
        if bar == 24:
            k = 1
        root, notes = chords[k]
        for j, key in enumerate(notes):
            play(b + 0.014 * j, key, 0.082, "key", 1.64, (j - 1.5) * 0.24)
            if bar not in (0, 1, 7, 10, 17, 21):
                play(b + 2.55 + 0.012 * j, key, 0.049, "key", 0.59, (1.5 - j) * 0.24)
        play(b, root, 0.23, "bass", 0.91)
        if bar != 24:
            play(b + 1.57, root + 12, 0.084, "bass", 0.32)
            play(b + 2, root + 7, 0.14, "bass", 0.78)
            if bar % 2:
                play(b + 3.54, root + 5, 0.085, "bass", 0.3)
        if bar not in [1, 7, 8, 14, 17, 18, 21]:
            for j, offset in enumerate(
                [0.56, 1, 1.56, 3] if bar % 2 == 0 else [0, 1.56, 2, 2.56]
            ):
                play(
                    b + offset,
                    mel[k][j],
                    0.124 if j != 2 else 0.09,
                    "pluck",
                    0.94,
                    0.28 if bar % 2 else -0.2,
                )
        if bar not in (0, 7, 8, 17, 21):
            for j in [0, 2]:
                play(b + j, 0, 0.12, "kick", 0.4)
            for j in [1.01, 3.01]:
                play(b + j, 0, 0.099, "brush", 0.25, -0.2)
            for j in range(8):
                play(
                    b + j * 0.5 + 0.047 * (j % 2),
                    0,
                    0.027 if j % 2 else 0.017,
                    "hat",
                    0.104 if j % 4 else 0.18,
                    0.39,
                )
    for beat, n in [
        (1.56, 72),
        (2.55, 69),
        (3, 74),
        (28, 67),
        (29.57, 64),
        (31, 60),
        (36, 72),
        (40, 74),
        (44, 76),
        (46, 79),
        (62, 72),
        (64, 74),
        (68, 72),
        (70.5, 76),
        (72, 79),
        (74, 81),
        (84.55, 71),
        (85, 74),
        (86.55, 79),
        (87.55, 74),
        (88, 72),
        (92, 74),
        (94, 76),
        (95, 79),
        (96, 83),
        (97, 79),
    ]:
        play(beat, n, 0.125, "pluck", 1.5, 0.1)
    for j, n in enumerate([36, 52, 55, 59, 62]):
        play(98 + j * 0.014, n, 0.18 if j == 0 else 0.094, "key", 1.4)
    for t, v in [(0.144, 0.11), (0.246, 0.066), (0.39, 0.047)]:
        m = int(sr * t)
        out[m:] += v * out[:-m, ::-1]
    out[-24000:] *= np.linspace(1, 0, 24000)[:, None]
    out = 0.84 * np.tanh(out * 1.52)
    wavfile.write(dest, sr, (out * 32767).astype("int16"))
