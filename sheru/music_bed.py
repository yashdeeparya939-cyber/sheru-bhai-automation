"""Generate an original cinematic underscore locally (no copied or downloaded track)."""
from __future__ import annotations

import math
import struct
import wave
from pathlib import Path

SAMPLE_RATE = 22050
CHORDS = (
    (73.42, 110.00, 146.83, 174.61),   # D minor
    (58.27, 87.31, 116.54, 146.83),    # Bb
    (87.31, 130.81, 174.61, 220.00),   # F
    (65.41, 98.00, 130.81, 164.81),    # C
)


def create_music_bed(path: Path, duration: float) -> None:
    """Write a restrained, stereo royal/cinematic music bed as 16-bit WAV."""
    duration = max(5.0, min(float(duration), 90.0))
    frame_count = int(duration * SAMPLE_RATE)
    tau = 2.0 * math.pi
    chunk = bytearray()

    with wave.open(str(path), "wb") as output:
        output.setnchannels(2)
        output.setsampwidth(2)
        output.setframerate(SAMPLE_RATE)

        for index in range(frame_count):
            t = index / SAMPLE_RATE
            chord_index = int(t / 4.0) % len(CHORDS)
            local = t % 4.0
            root, third, fifth, octave = CHORDS[chord_index]

            # Warm sustained harmony, with a gentle swell at chord changes.
            swell = 0.78 + 0.22 * min(1.0, local / 0.9)
            pad = swell * (
                0.20 * math.sin(tau * third * t)
                + 0.12 * math.sin(tau * fifth * t)
                + 0.08 * math.sin(tau * octave * t)
                + 0.025 * math.sin(tau * (fifth * 2.0) * t)
            )

            # Slow low pulse and soft cinematic impact; intentionally understated.
            beat = t % 1.5
            bass = 0.16 * math.exp(-beat * 2.8) * math.sin(tau * root * t)
            thump = 0.09 * math.exp(-beat * 11.0) * math.sin(tau * (48.0 - 8.0 * beat) * t)
            shimmer = 0.012 * math.sin(tau * 440.0 * t) * (0.5 + 0.5 * math.sin(tau * 0.18 * t))

            fade_in = min(1.0, t / 1.2)
            fade_out = min(1.0, max(0.0, (duration - t) / 2.5))
            sample = (pad + bass + thump + shimmer) * fade_in * fade_out * 0.62
            left = max(-0.95, min(0.95, sample * 0.99))
            right = max(-0.95, min(0.95, sample * 1.01))
            chunk.extend(struct.pack("<hh", int(left * 32767), int(right * 32767)))

            if len(chunk) >= 65536:
                output.writeframesraw(chunk)
                chunk.clear()

        if chunk:
            output.writeframesraw(chunk)
