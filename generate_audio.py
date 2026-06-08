#!/usr/bin/env python3
"""
Generate WAV audio files for Sonic The Hedgehog 2 CD (Sega Mega-CD)
These are CD-DA compatible audio tracks: 44100 Hz, 16-bit, Stereo PCM
Each track corresponds to the music that would play from the Mega-CD disc.
"""

import struct
import wave
import math
import os

# CD-DA standard parameters
SAMPLE_RATE = 44100
BITS = 16
CHANNELS = 2

# Sonic 2 music note frequencies (MIDI-like)
NOTES = {
    'C2': 65.41, 'D2': 73.42, 'E2': 82.41, 'F2': 87.31, 'G2': 98.00, 'A2': 110.00, 'B2': 123.47,
    'C3': 130.81, 'C#3': 138.59, 'D3': 146.83, 'D#3': 155.56, 'E3': 164.81, 'F3': 174.61,
    'F#3': 185.00, 'G3': 196.00, 'G#3': 207.65, 'A3': 220.00, 'A#3': 233.08, 'B3': 246.94,
    'C4': 261.63, 'C#4': 277.18, 'D4': 293.66, 'D#4': 311.13, 'E4': 329.63, 'F4': 349.23,
    'F#4': 369.99, 'G4': 392.00, 'G#4': 415.30, 'A4': 440.00, 'A#4': 466.16, 'B4': 493.88,
    'C5': 523.25, 'C#5': 554.37, 'D5': 587.33, 'D#5': 622.25, 'E5': 659.25, 'F5': 698.46,
    'F#5': 739.99, 'G5': 783.99, 'G#5': 830.61, 'A5': 880.00, 'A#5': 932.33, 'B5': 987.77,
    'C6': 1046.50, 'D6': 1174.66, 'E6': 1318.51,
    'R': 0,  # Rest
}

def note_freq(name):
    return NOTES.get(name, 0)

def generate_sine(freq, duration, sample_rate=SAMPLE_RATE, volume=0.3):
    """Generate a sine wave tone."""
    if freq == 0:
        return [0.0] * int(sample_rate * duration)
    num_samples = int(sample_rate * duration)
    samples = []
    for i in range(num_samples):
        t = i / sample_rate
        # Add envelope for smooth attack/release
        envelope = 1.0
        attack = 0.01
        release = 0.05
        if t < attack:
            envelope = t / attack
        elif t > duration - release:
            envelope = (duration - t) / release
        val = volume * envelope * math.sin(2 * math.pi * freq * t)
        samples.append(val)
    return samples

def generate_square(freq, duration, sample_rate=SAMPLE_RATE, volume=0.2):
    """Generate a square wave (FM synthesis style like Genesis YM2612)."""
    if freq == 0:
        return [0.0] * int(sample_rate * duration)
    num_samples = int(sample_rate * duration)
    samples = []
    for i in range(num_samples):
        t = i / sample_rate
        envelope = 1.0
        attack = 0.005
        release = 0.03
        if t < attack:
            envelope = t / attack
        elif t > duration - release:
            envelope = (duration - t) / release
        val = volume * envelope * (1.0 if math.sin(2 * math.pi * freq * t) >= 0 else -1.0)
        samples.append(val)
    return samples

def generate_bass(freq, duration, sample_rate=SAMPLE_RATE, volume=0.25):
    """Generate a bass tone (sine with harmonics)."""
    if freq == 0:
        return [0.0] * int(sample_rate * duration)
    num_samples = int(sample_rate * duration)
    samples = []
    for i in range(num_samples):
        t = i / sample_rate
        envelope = 1.0
        attack = 0.01
        release = 0.05
        if t < attack:
            envelope = t / attack
        elif t > duration - release:
            envelope = (duration - t) / release
        val = volume * envelope * (
            math.sin(2 * math.pi * freq * t) * 0.7 +
            math.sin(2 * math.pi * freq * 2 * t) * 0.2 +
            math.sin(2 * math.pi * freq * 3 * t) * 0.1
        )
        samples.append(val)
    return samples

def generate_drums(duration, bpm, sample_rate=SAMPLE_RATE, volume=0.15):
    """Generate a simple drum pattern."""
    num_samples = int(sample_rate * duration)
    samples = [0.0] * num_samples
    beat_interval = 60.0 / bpm
    # Kick on beats 1,3; snare on 2,4
    for beat in range(int(duration / beat_interval)):
        beat_time = beat * beat_interval
        beat_sample = int(beat_time * sample_rate)
        if beat % 2 == 0:  # Kick
            for j in range(min(2000, num_samples - beat_sample)):
                t = j / sample_rate
                freq = 150 * math.exp(-t * 30)
                samples[beat_sample + j] += volume * math.sin(2 * math.pi * freq * t) * math.exp(-t * 20)
        else:  # Snare noise
            import random
            for j in range(min(4000, num_samples - beat_sample)):
                t = j / sample_rate
                samples[beat_sample + j] += volume * (random.random() * 2 - 1) * math.exp(-t * 15)
    return samples

def mix_samples(*sample_lists):
    """Mix multiple sample lists together."""
    max_len = max(len(s) for s in sample_lists)
    mixed = [0.0] * max_len
    for s in sample_lists:
        for i in range(len(s)):
            mixed[i] += s[i]
    # Clip
    for i in range(max_len):
        if mixed[i] > 1.0:
            mixed[i] = 1.0
        elif mixed[i] < -1.0:
            mixed[i] = -1.0
    return mixed

def generate_melody(melody_notes, bpm, waveform='sine', volume=0.3):
    """Generate a melody from a list of (note_name, beats) tuples."""
    beat_duration = 60.0 / bpm
    all_samples = []
    for note_name, beats in melody_notes:
        duration = beats * beat_duration
        freq = note_freq(note_name)
        if waveform == 'square':
            samples = generate_square(freq, duration, volume=volume)
        elif waveform == 'bass':
            samples = generate_bass(freq, duration, volume=volume)
        else:
            samples = generate_sine(freq, duration, volume=volume)
        all_samples.extend(samples)
    return all_samples

def write_wav(filename, samples, sample_rate=SAMPLE_RATE, channels=CHANNELS, bits=BITS):
    """Write samples to a WAV file."""
    os.makedirs(os.path.dirname(filename), exist_ok=True) if os.path.dirname(filename) else None
    with wave.open(filename, 'w') as w:
        w.setnchannels(channels)
        w.setsampwidth(bits // 8)
        w.setframerate(sample_rate)
        for s in samples:
            # Clamp
            s = max(-1.0, min(1.0, s))
            val = int(s * (2 ** (bits - 1) - 1))
            data = struct.pack('<h', val)
            # Stereo: same data for both channels
            w.writeframesraw(data * channels)

def write_wav_stereo(filename, left_samples, right_samples, sample_rate=SAMPLE_RATE, bits=BITS):
    """Write stereo WAV file with separate L/R channels."""
    os.makedirs(os.path.dirname(filename), exist_ok=True) if os.path.dirname(filename) else None
    max_len = max(len(left_samples), len(right_samples))
    # Pad shorter channel
    while len(left_samples) < max_len:
        left_samples.append(0.0)
    while len(right_samples) < max_len:
        right_samples.append(0.0)
    with wave.open(filename, 'w') as w:
        w.setnchannels(2)
        w.setsampwidth(bits // 8)
        w.setframerate(sample_rate)
        for i in range(max_len):
            l = max(-1.0, min(1.0, left_samples[i]))
            r = max(-1.0, min(1.0, right_samples[i]))
            l_val = int(l * (2 ** (bits - 1) - 1))
            r_val = int(r * (2 ** (bits - 1) - 1))
            w.writeframesraw(struct.pack('<h', l_val))
            w.writeframesraw(struct.pack('<h', r_val))

# Sonic 2 melody patterns (simplified representations of the iconic tracks)
# Each entry: (note_name, duration_in_beats)

def generate_emerald_hill_zone():
    """Emerald Hill Zone - upbeat, energetic theme."""
    bpm = 150
    melody = [
        ('E5', 0.5), ('G5', 0.5), ('A5', 0.5), ('G5', 0.5), ('E5', 1.0),
        ('D5', 0.5), ('E5', 0.5), ('D5', 0.5), ('C5', 0.5), ('D5', 1.0),
        ('E5', 0.5), ('G5', 0.5), ('A5', 0.5), ('B5', 0.5), ('A5', 0.5), ('G5', 0.5),
        ('E5', 0.5), ('D5', 0.5), ('C5', 1.0),
        ('C5', 0.5), ('D5', 0.5), ('E5', 0.5), ('C5', 0.5),
        ('D5', 0.5), ('E5', 0.5), ('G5', 0.5), ('E5', 0.5),
        ('A5', 1.0), ('G5', 0.5), ('E5', 0.5),
        ('D5', 1.0), ('C5', 0.5), ('D5', 0.5),
        ('E5', 2.0), ('R', 1.0),
    ]
    bass = [
        ('C3', 1), ('G3', 1), ('C3', 1), ('G3', 1),
        ('A2', 1), ('E3', 1), ('A2', 1), ('E3', 1),
        ('F2', 1), ('C3', 1), ('G2', 1), ('D3', 1),
        ('C3', 1), ('G3', 1), ('C3', 1), ('G3', 1),
        ('A2', 1), ('E3', 1), ('F2', 1), ('C3', 1),
        ('G2', 1), ('D3', 1), ('C3', 2), ('R', 1),
    ]
    duration = 24 * (60.0 / bpm)
    mel_samples = generate_melody(melody, bpm, 'square', 0.25)
    bass_samples = generate_melody(bass, bpm, 'bass', 0.2)
    drum_samples = generate_drums(duration, bpm, 0.12)
    # Make loops to extend the track
    for _ in range(3):
        mel_samples.extend(generate_melody(melody, bpm, 'square', 0.25))
        bass_samples.extend(generate_melody(bass, bpm, 'bass', 0.2))
        drum_samples.extend(generate_drums(duration, bpm, 0.12))
    return mix_samples(mel_samples, bass_samples, drum_samples)

def generate_chemical_plant_zone():
    """Chemical Plant Zone - fast, techy theme."""
    bpm = 160
    melody = [
        ('E5', 0.5), ('F#5', 0.5), ('G5', 0.5), ('A5', 0.5),
        ('B5', 0.5), ('A5', 0.5), ('G5', 0.5), ('F#5', 0.5),
        ('E5', 1.0), ('D5', 0.5), ('E5', 0.5),
        ('F#5', 1.0), ('E5', 0.5), ('D5', 0.5),
        ('C5', 0.5), ('D5', 0.5), ('E5', 0.5), ('C5', 0.5),
        ('D5', 0.5), ('E5', 0.5), ('G5', 1.0),
        ('F#5', 0.5), ('E5', 0.5), ('D5', 1.0),
        ('E5', 2.0), ('R', 0.5),
    ]
    bass = [
        ('A2', 0.5), ('A3', 0.5), ('A2', 0.5), ('A3', 0.5),
        ('E3', 0.5), ('E3', 0.5), ('A2', 0.5), ('A3', 0.5),
        ('D3', 0.5), ('D3', 0.5), ('G2', 0.5), ('G3', 0.5),
        ('A2', 1.0), ('E3', 1.0),
        ('A2', 0.5), ('A3', 0.5), ('E3', 1.0), ('R', 0.5),
    ]
    duration = 16 * (60.0 / bpm)
    mel_samples = generate_melody(melody, bpm, 'square', 0.25)
    bass_samples = generate_melody(bass, bpm, 'bass', 0.2)
    drum_samples = generate_drums(duration, bpm, 0.12)
    for _ in range(3):
        mel_samples.extend(generate_melody(melody, bpm, 'square', 0.25))
        bass_samples.extend(generate_melody(bass, bpm, 'bass', 0.2))
        drum_samples.extend(generate_drums(duration, bpm, 0.12))
    return mix_samples(mel_samples, bass_samples, drum_samples)

def generate_casino_night_zone():
    """Casino Night Zone - jazzy, upbeat pinball theme."""
    bpm = 140
    melody = [
        ('E5', 0.5), ('D5', 0.5), ('C5', 0.5), ('D5', 0.5),
        ('E5', 0.5), ('E5', 0.5), ('E5', 0.5), ('R', 0.5),
        ('D5', 0.5), ('C5', 0.5), ('B4', 0.5), ('C5', 0.5),
        ('D5', 0.5), ('D5', 0.5), ('D5', 0.5), ('R', 0.5),
        ('C5', 0.5), ('D5', 0.5), ('E5', 0.5), ('G5', 0.5),
        ('A5', 0.5), ('G5', 0.5), ('E5', 0.5), ('C5', 0.5),
        ('D5', 1.0), ('C5', 0.5), ('D5', 0.5),
        ('E5', 2.0), ('R', 0.5),
    ]
    bass = [
        ('C3', 1), ('G3', 1), ('C3', 1), ('G3', 1),
        ('A2', 1), ('E3', 1), ('F2', 1), ('C3', 1),
        ('G2', 1), ('D3', 1), ('C3', 1), ('G3', 1),
        ('C3', 2), ('R', 0.5),
    ]
    duration = 16 * (60.0 / bpm)
    mel_samples = generate_melody(melody, bpm, 'square', 0.25)
    bass_samples = generate_melody(bass, bpm, 'bass', 0.2)
    drum_samples = generate_drums(duration, bpm, 0.1)
    for _ in range(3):
        mel_samples.extend(generate_melody(melody, bpm, 'square', 0.25))
        bass_samples.extend(generate_melody(bass, bpm, 'bass', 0.2))
        drum_samples.extend(generate_drums(duration, bpm, 0.1))
    return mix_samples(mel_samples, bass_samples, drum_samples)

def generate_hill_top_zone():
    """Hill Top Zone - adventurous, mountain theme."""
    bpm = 130
    melody = [
        ('G5', 0.5), ('A5', 0.5), ('B5', 0.5), ('G5', 0.5),
        ('A5', 0.5), ('G5', 0.5), ('E5', 0.5), ('D5', 0.5),
        ('C5', 1.0), ('D5', 0.5), ('E5', 0.5),
        ('G5', 1.0), ('A5', 0.5), ('G5', 0.5),
        ('E5', 0.5), ('D5', 0.5), ('C5', 0.5), ('D5', 0.5),
        ('E5', 1.0), ('C5', 0.5), ('D5', 0.5),
        ('E5', 2.0), ('R', 0.5),
    ]
    bass = [
        ('C3', 1), ('G3', 1), ('A2', 1), ('E3', 1),
        ('F2', 1), ('C3', 1), ('G2', 1), ('D3', 1),
        ('C3', 1), ('G3', 1), ('C3', 2), ('R', 0.5),
    ]
    duration = 16 * (60.0 / bpm)
    mel_samples = generate_melody(melody, bpm, 'sine', 0.3)
    bass_samples = generate_melody(bass, bpm, 'bass', 0.2)
    drum_samples = generate_drums(duration, bpm, 0.1)
    for _ in range(3):
        mel_samples.extend(generate_melody(melody, bpm, 'sine', 0.3))
        bass_samples.extend(generate_melody(bass, bpm, 'bass', 0.2))
        drum_samples.extend(generate_drums(duration, bpm, 0.1))
    return mix_samples(mel_samples, bass_samples, drum_samples)

def generate_mystic_cave_zone():
    """Mystic Cave Zone - dark, mysterious theme."""
    bpm = 120
    melody = [
        ('E4', 0.5), ('F4', 0.5), ('G4', 0.5), ('E4', 0.5),
        ('D4', 0.5), ('E4', 0.5), ('C4', 0.5), ('D4', 0.5),
        ('E4', 1.0), ('D4', 0.5), ('C4', 0.5),
        ('B3', 0.5), ('C4', 0.5), ('D4', 0.5), ('E4', 0.5),
        ('C4', 1.0), ('D4', 0.5), ('E4', 0.5),
        ('F4', 1.0), ('E4', 0.5), ('D4', 0.5),
        ('E4', 2.0), ('R', 0.5),
    ]
    bass = [
        ('A2', 0.5), ('A2', 0.5), ('E3', 0.5), ('E3', 0.5),
        ('C3', 0.5), ('C3', 0.5), ('G2', 0.5), ('G2', 0.5),
        ('A2', 1.0), ('E3', 1.0),
        ('F2', 1.0), ('C3', 1.0),
        ('A2', 2.0), ('R', 0.5),
    ]
    duration = 16 * (60.0 / bpm)
    mel_samples = generate_melody(melody, bpm, 'square', 0.2)
    bass_samples = generate_melody(bass, bpm, 'bass', 0.2)
    drum_samples = generate_drums(duration, bpm, 0.08)
    for _ in range(3):
        mel_samples.extend(generate_melody(melody, bpm, 'square', 0.2))
        bass_samples.extend(generate_melody(bass, bpm, 'bass', 0.2))
        drum_samples.extend(generate_drums(duration, bpm, 0.08))
    return mix_samples(mel_samples, bass_samples, drum_samples)

def generate_oil_ocean_zone():
    """Oil Ocean Zone - middle-eastern flavored theme."""
    bpm = 125
    melody = [
        ('C5', 0.5), ('D5', 0.5), ('E5', 0.5), ('F5', 0.5),
        ('G5', 0.5), ('F5', 0.5), ('E5', 0.5), ('D5', 0.5),
        ('C5', 1.0), ('D5', 0.5), ('E5', 0.5),
        ('F5', 0.5), ('E5', 0.5), ('D5', 0.5), ('C5', 0.5),
        ('D5', 1.0), ('C5', 0.5), ('D5', 0.5),
        ('E5', 2.0), ('R', 0.5),
    ]
    bass = [
        ('C3', 1), ('G3', 1), ('A2', 1), ('E3', 1),
        ('F2', 1), ('C3', 1), ('G2', 1), ('D3', 1),
        ('C3', 2), ('R', 0.5),
    ]
    duration = 14 * (60.0 / bpm)
    mel_samples = generate_melody(melody, bpm, 'sine', 0.3)
    bass_samples = generate_melody(bass, bpm, 'bass', 0.2)
    drum_samples = generate_drums(duration, bpm, 0.1)
    for _ in range(3):
        mel_samples.extend(generate_melody(melody, bpm, 'sine', 0.3))
        bass_samples.extend(generate_melody(bass, bpm, 'bass', 0.2))
        drum_samples.extend(generate_drums(duration, bpm, 0.1))
    return mix_samples(mel_samples, bass_samples, drum_samples)

def generate_metropolis_zone():
    """Metropolis Zone - heavy, industrial theme."""
    bpm = 135
    melody = [
        ('E5', 0.5), ('E5', 0.5), ('R', 0.5), ('E5', 0.5),
        ('F5', 0.5), ('E5', 0.5), ('D5', 0.5), ('E5', 0.5),
        ('C5', 1.0), ('D5', 0.5), ('E5', 0.5),
        ('F5', 0.5), ('E5', 0.5), ('D5', 1.0),
        ('C5', 0.5), ('D5', 0.5), ('E5', 0.5), ('C5', 0.5),
        ('D5', 1.0), ('E5', 2.0), ('R', 0.5),
    ]
    bass = [
        ('A2', 0.5), ('A2', 0.5), ('E3', 0.5), ('E3', 0.5),
        ('C3', 0.5), ('C3', 0.5), ('G2', 0.5), ('G2', 0.5),
        ('A2', 1.0), ('E3', 1.0),
        ('F2', 1.0), ('C3', 1.0),
        ('A2', 2.0), ('R', 0.5),
    ]
    duration = 16 * (60.0 / bpm)
    mel_samples = generate_melody(melody, bpm, 'square', 0.25)
    bass_samples = generate_melody(bass, bpm, 'bass', 0.2)
    drum_samples = generate_drums(duration, bpm, 0.12)
    for _ in range(3):
        mel_samples.extend(generate_melody(melody, bpm, 'square', 0.25))
        bass_samples.extend(generate_melody(bass, bpm, 'bass', 0.2))
        drum_samples.extend(generate_drums(duration, bpm, 0.12))
    return mix_samples(mel_samples, bass_samples, drum_samples)

def generate_sky_chase_zone():
    """Sky Chase Zone - calm, sky-flying theme."""
    bpm = 110
    melody = [
        ('E5', 1.0), ('G5', 0.5), ('A5', 0.5),
        ('G5', 1.0), ('E5', 0.5), ('D5', 0.5),
        ('C5', 1.0), ('D5', 0.5), ('E5', 0.5),
        ('G5', 1.0), ('A5', 0.5), ('G5', 0.5),
        ('E5', 1.0), ('C5', 0.5), ('D5', 0.5),
        ('E5', 2.0), ('R', 0.5),
    ]
    bass = [
        ('C3', 2), ('G3', 2),
        ('A2', 2), ('E3', 2),
        ('F2', 2), ('C3', 2),
        ('C3', 2), ('R', 0.5),
    ]
    duration = 16 * (60.0 / bpm)
    mel_samples = generate_melody(melody, bpm, 'sine', 0.3)
    bass_samples = generate_melody(bass, bpm, 'bass', 0.2)
    for _ in range(3):
        mel_samples.extend(generate_melody(melody, bpm, 'sine', 0.3))
        bass_samples.extend(generate_melody(bass, bpm, 'bass', 0.2))
    return mix_samples(mel_samples, bass_samples)

def generate_wing_fortress_zone():
    """Wing Fortress Zone - tense, airborne theme."""
    bpm = 145
    melody = [
        ('A5', 0.5), ('G5', 0.5), ('F5', 0.5), ('E5', 0.5),
        ('D5', 0.5), ('E5', 0.5), ('F5', 0.5), ('G5', 0.5),
        ('A5', 1.0), ('G5', 0.5), ('F5', 0.5),
        ('E5', 0.5), ('F5', 0.5), ('G5', 1.0),
        ('A5', 0.5), ('B5', 0.5), ('A5', 0.5), ('G5', 0.5),
        ('A5', 2.0), ('R', 0.5),
    ]
    bass = [
        ('A2', 1), ('E3', 1), ('D3', 1), ('A2', 1),
        ('F2', 1), ('C3', 1), ('G2', 1), ('D3', 1),
        ('A2', 2), ('R', 0.5),
    ]
    duration = 14 * (60.0 / bpm)
    mel_samples = generate_melody(melody, bpm, 'square', 0.25)
    bass_samples = generate_melody(bass, bpm, 'bass', 0.2)
    drum_samples = generate_drums(duration, bpm, 0.1)
    for _ in range(3):
        mel_samples.extend(generate_melody(melody, bpm, 'square', 0.25))
        bass_samples.extend(generate_melody(bass, bpm, 'bass', 0.2))
        drum_samples.extend(generate_drums(duration, bpm, 0.1))
    return mix_samples(mel_samples, bass_samples, drum_samples)

def generate_death_egg_zone():
    """Death Egg Zone - dark, final zone theme."""
    bpm = 128
    melody = [
        ('E4', 0.5), ('F4', 0.5), ('G4', 0.5), ('A4', 0.5),
        ('G4', 0.5), ('F4', 0.5), ('E4', 0.5), ('D4', 0.5),
        ('C4', 1.0), ('D4', 0.5), ('E4', 0.5),
        ('F4', 0.5), ('E4', 0.5), ('D4', 1.0),
        ('C4', 0.5), ('D4', 0.5), ('E4', 0.5), ('C4', 0.5),
        ('D4', 2.0), ('R', 0.5),
    ]
    bass = [
        ('C3', 0.5), ('C3', 0.5), ('G2', 0.5), ('G2', 0.5),
        ('A2', 0.5), ('A2', 0.5), ('E2', 0.5), ('E2', 0.5),
        ('F2', 1.0), ('C3', 1.0),
        ('G2', 1.0), ('D3', 1.0),
        ('C3', 2.0), ('R', 0.5),
    ]
    duration = 16 * (60.0 / bpm)
    mel_samples = generate_melody(melody, bpm, 'square', 0.2)
    bass_samples = generate_melody(bass, bpm, 'bass', 0.2)
    drum_samples = generate_drums(duration, bpm, 0.1)
    for _ in range(3):
        mel_samples.extend(generate_melody(melody, bpm, 'square', 0.2))
        bass_samples.extend(generate_melody(bass, bpm, 'bass', 0.2))
        drum_samples.extend(generate_drums(duration, bpm, 0.1))
    return mix_samples(mel_samples, bass_samples, drum_samples)

def generate_boss_theme():
    """Boss Theme - intense, urgent."""
    bpm = 155
    melody = [
        ('E5', 0.25), ('E5', 0.25), ('R', 0.25), ('E5', 0.25),
        ('F5', 0.5), ('E5', 0.5),
        ('D5', 0.25), ('D5', 0.25), ('R', 0.25), ('D5', 0.25),
        ('E5', 0.5), ('D5', 0.5),
        ('C5', 0.5), ('D5', 0.5), ('E5', 0.5), ('C5', 0.5),
        ('D5', 1.0), ('E5', 1.0),
        ('C5', 0.5), ('D5', 0.5), ('E5', 1.0), ('R', 0.5),
    ]
    bass = [
        ('A2', 0.5), ('A2', 0.5), ('E3', 0.5), ('E3', 0.5),
        ('C3', 0.5), ('C3', 0.5), ('G2', 0.5), ('G2', 0.5),
        ('A2', 1.0), ('E3', 1.0),
        ('F2', 1.0), ('C3', 1.0), ('A2', 1.0), ('R', 0.5),
    ]
    duration = 16 * (60.0 / bpm)
    mel_samples = generate_melody(melody, bpm, 'square', 0.25)
    bass_samples = generate_melody(bass, bpm, 'bass', 0.25)
    drum_samples = generate_drums(duration, bpm, 0.15)
    for _ in range(4):
        mel_samples.extend(generate_melody(melody, bpm, 'square', 0.25))
        bass_samples.extend(generate_melody(bass, bpm, 'bass', 0.25))
        drum_samples.extend(generate_drums(duration, bpm, 0.15))
    return mix_samples(mel_samples, bass_samples, drum_samples)

def generate_super_sonic():
    """Super Sonic Theme - triumphant, powerful."""
    bpm = 160
    melody = [
        ('C5', 0.5), ('E5', 0.5), ('G5', 0.5), ('C6', 0.5),
        ('B5', 0.5), ('G5', 0.5), ('E5', 0.5), ('C5', 0.5),
        ('D5', 0.5), ('F5', 0.5), ('A5', 0.5), ('D6', 0.5),
        ('C6', 0.5), ('A5', 0.5), ('F5', 0.5), ('D5', 0.5),
        ('E5', 1.0), ('G5', 0.5), ('C6', 0.5),
        ('B5', 1.0), ('A5', 0.5), ('G5', 0.5),
        ('C6', 2.0), ('R', 0.5),
    ]
    bass = [
        ('C3', 1), ('G3', 1), ('D3', 1), ('A3', 1),
        ('F2', 1), ('C3', 1), ('G2', 1), ('D3', 1),
        ('C3', 2), ('G3', 2), ('C3', 2), ('R', 0.5),
    ]
    duration = 16 * (60.0 / bpm)
    mel_samples = generate_melody(melody, bpm, 'sine', 0.3)
    bass_samples = generate_melody(bass, bpm, 'bass', 0.2)
    drum_samples = generate_drums(duration, bpm, 0.12)
    for _ in range(3):
        mel_samples.extend(generate_melody(melody, bpm, 'sine', 0.3))
        bass_samples.extend(generate_melody(bass, bpm, 'bass', 0.2))
        drum_samples.extend(generate_drums(duration, bpm, 0.12))
    return mix_samples(mel_samples, bass_samples, drum_samples)

def generate_special_stage():
    """Special Stage - psychedelic, half-pipe theme."""
    bpm = 170
    melody = [
        ('E5', 0.25), ('G5', 0.25), ('A5', 0.25), ('B5', 0.25),
        ('C6', 0.25), ('B5', 0.25), ('A5', 0.25), ('G5', 0.25),
        ('E5', 0.5), ('D5', 0.5),
        ('C5', 0.25), ('D5', 0.25), ('E5', 0.25), ('G5', 0.25),
        ('A5', 0.5), ('G5', 0.5),
        ('E5', 1.0), ('R', 0.5),
    ]
    bass = [
        ('C3', 0.5), ('G3', 0.5), ('A2', 0.5), ('E3', 0.5),
        ('F2', 0.5), ('C3', 0.5), ('G2', 0.5), ('D3', 0.5),
        ('C3', 1.0), ('R', 0.5),
    ]
    duration = 12 * (60.0 / bpm)
    mel_samples = generate_melody(melody, bpm, 'square', 0.25)
    bass_samples = generate_melody(bass, bpm, 'bass', 0.2)
    drum_samples = generate_drums(duration, bpm, 0.12)
    for _ in range(4):
        mel_samples.extend(generate_melody(melody, bpm, 'square', 0.25))
        bass_samples.extend(generate_melody(bass, bpm, 'bass', 0.2))
        drum_samples.extend(generate_drums(duration, bpm, 0.12))
    return mix_samples(mel_samples, bass_samples, drum_samples)

def generate_title_theme():
    """Title Screen Theme."""
    bpm = 120
    melody = [
        ('E5', 1.0), ('G5', 0.5), ('A5', 0.5),
        ('G5', 1.0), ('E5', 1.0),
        ('C5', 0.5), ('D5', 0.5), ('E5', 1.0),
        ('D5', 0.5), ('C5', 0.5), ('D5', 1.0),
        ('E5', 2.0), ('R', 1.0),
    ]
    mel_samples = generate_melody(melody, bpm, 'sine', 0.3)
    bass_samples = generate_melody([('C3', 2), ('G3', 2), ('A2', 2), ('E3', 2), ('C3', 2), ('R', 1)], bpm, 'bass', 0.2)
    return mix_samples(mel_samples, bass_samples)

def generate_staff_roll():
    """Staff Roll / Ending Theme."""
    bpm = 115
    melody = [
        ('C5', 0.5), ('E5', 0.5), ('G5', 0.5), ('E5', 0.5),
        ('A5', 0.5), ('G5', 0.5), ('E5', 0.5), ('C5', 0.5),
        ('D5', 1.0), ('E5', 0.5), ('G5', 0.5),
        ('A5', 1.0), ('G5', 0.5), ('E5', 0.5),
        ('C5', 1.0), ('D5', 0.5), ('C5', 0.5),
        ('C5', 2.0), ('R', 0.5),
    ]
    bass = [
        ('C3', 1), ('G3', 1), ('A2', 1), ('E3', 1),
        ('F2', 1), ('C3', 1), ('G2', 1), ('D3', 1),
        ('C3', 2), ('R', 0.5),
    ]
    duration = 14 * (60.0 / bpm)
    mel_samples = generate_melody(melody, bpm, 'sine', 0.3)
    bass_samples = generate_melody(bass, bpm, 'bass', 0.2)
    drum_samples = generate_drums(duration, bpm, 0.08)
    for _ in range(2):
        mel_samples.extend(generate_melody(melody, bpm, 'sine', 0.3))
        bass_samples.extend(generate_melody(bass, bpm, 'bass', 0.2))
        drum_samples.extend(generate_drums(duration, bpm, 0.08))
    return mix_samples(mel_samples, bass_samples, drum_samples)

def generate_sega_logo():
    """SEGA Logo jingle."""
    bpm = 200
    melody = [
        ('C5', 0.25), ('E5', 0.25), ('G5', 0.25), ('C6', 1.0), ('R', 0.5),
    ]
    return generate_melody(melody, bpm, 'sine', 0.4)

def generate_game_over():
    """Game Over jingle."""
    bpm = 180
    melody = [
        ('E5', 0.5), ('D5', 0.5), ('C5', 1.0), ('R', 0.5),
        ('B4', 0.5), ('A4', 0.5), ('G4', 1.5), ('R', 1.0),
    ]
    return generate_melody(melody, bpm, 'sine', 0.3)

def generate_1up():
    """1-Up jingle."""
    bpm = 240
    melody = [
        ('C5', 0.125), ('E5', 0.125), ('G5', 0.125), ('C6', 0.25), ('R', 0.25),
    ]
    return generate_melody(melody, bpm, 'sine', 0.35)

def generate_stage_clear():
    """Stage Clear jingle."""
    bpm = 200
    melody = [
        ('C5', 0.25), ('D5', 0.25), ('E5', 0.25), ('G5', 0.5), ('R', 0.25),
        ('A5', 0.25), ('G5', 0.75), ('R', 0.5),
    ]
    return generate_melody(melody, bpm, 'sine', 0.3)

def generate_continue():
    """Continue screen jingle."""
    bpm = 100
    melody = [
        ('E5', 1.0), ('D5', 0.5), ('C5', 0.5),
        ('D5', 1.0), ('C5', 0.5), ('B4', 0.5),
        ('C5', 2.0), ('R', 1.0),
    ]
    return generate_melody(melody, bpm, 'sine', 0.3)

def generate_drowning():
    """Drowning warning jingle - urgent alarm."""
    bpm = 240
    melody = [
        ('A5', 0.125), ('A5', 0.125), ('A5', 0.125), ('A5', 0.125),
        ('A5', 0.125), ('A5', 0.125), ('A5', 0.125), ('A5', 0.125),
        ('R', 0.5),
    ]
    return generate_melody(melody, bpm, 'square', 0.35)

def generate_chaos_emerald():
    """Chaos Emerald jingle."""
    bpm = 160
    melody = [
        ('C5', 0.25), ('E5', 0.25), ('G5', 0.25), ('E5', 0.25),
        ('C6', 0.5), ('G5', 0.5), ('E5', 1.0), ('R', 0.5),
    ]
    return generate_melody(melody, bpm, 'sine', 0.3)

def generate_aquatic_ruin_zone():
    """Aquatic Ruin Zone - water-themed, mysterious."""
    bpm = 138
    melody = [
        ('E5', 0.5), ('D5', 0.5), ('C5', 0.5), ('D5', 0.5),
        ('E5', 1.0), ('R', 0.5),
        ('G5', 0.5), ('A5', 0.5), ('G5', 0.5), ('E5', 0.5),
        ('D5', 1.0), ('C5', 0.5), ('D5', 0.5),
        ('E5', 2.0), ('R', 0.5),
    ]
    bass = [
        ('C3', 1), ('G3', 1), ('A2', 1), ('E3', 1),
        ('F2', 1), ('C3', 1), ('C3', 2), ('R', 0.5),
    ]
    duration = 12 * (60.0 / bpm)
    mel_samples = generate_melody(melody, bpm, 'sine', 0.3)
    bass_samples = generate_melody(bass, bpm, 'bass', 0.2)
    drum_samples = generate_drums(duration, bpm, 0.08)
    for _ in range(3):
        mel_samples.extend(generate_melody(melody, bpm, 'sine', 0.3))
        bass_samples.extend(generate_melody(bass, bpm, 'bass', 0.2))
        drum_samples.extend(generate_drums(duration, bpm, 0.08))
    return mix_samples(mel_samples, bass_samples, drum_samples)

def generate_option_menu():
    """Option / Menu screen theme."""
    bpm = 100
    melody = [
        ('C5', 0.5), ('E5', 0.5), ('G5', 0.5), ('E5', 0.5),
        ('A5', 0.5), ('G5', 0.5), ('E5', 0.5), ('C5', 0.5),
        ('D5', 1.0), ('E5', 0.5), ('C5', 0.5),
        ('D5', 2.0), ('R', 0.5),
    ]
    bass = [
        ('C3', 2), ('G3', 2), ('A2', 2), ('E3', 2),
        ('F2', 2), ('C3', 2), ('C3', 2), ('R', 0.5),
    ]
    duration = 14 * (60.0 / bpm)
    mel_samples = generate_melody(melody, bpm, 'sine', 0.25)
    bass_samples = generate_melody(bass, bpm, 'bass', 0.15)
    for _ in range(2):
        mel_samples.extend(generate_melody(melody, bpm, 'sine', 0.25))
        bass_samples.extend(generate_melody(bass, bpm, 'bass', 0.15))
    return mix_samples(mel_samples, bass_samples)

def generate_game_results():
    """Game Results screen theme."""
    bpm = 140
    melody = [
        ('C5', 0.5), ('D5', 0.5), ('E5', 0.5), ('C5', 0.5),
        ('E5', 0.5), ('G5', 0.5), ('E5', 0.5), ('C5', 0.5),
        ('D5', 1.0), ('E5', 0.5), ('G5', 0.5),
        ('C6', 2.0), ('R', 0.5),
    ]
    bass = [
        ('C3', 1), ('G3', 1), ('A2', 1), ('E3', 1),
        ('F2', 1), ('C3', 1), ('C3', 2), ('R', 0.5),
    ]
    duration = 10 * (60.0 / bpm)
    mel_samples = generate_melody(melody, bpm, 'sine', 0.3)
    bass_samples = generate_melody(bass, bpm, 'bass', 0.2)
    drum_samples = generate_drums(duration, bpm, 0.1)
    for _ in range(2):
        mel_samples.extend(generate_melody(melody, bpm, 'sine', 0.3))
        bass_samples.extend(generate_melody(bass, bpm, 'bass', 0.2))
        drum_samples.extend(generate_drums(duration, bpm, 0.1))
    return mix_samples(mel_samples, bass_samples, drum_samples)


# Define all tracks with track numbers (matching Sonic 2 CD CD-DA track layout)
# Track 01 is DATA (the game program), audio starts at Track 02
TRACKS = [
    (2, "Emerald Hill Zone", generate_emerald_hill_zone),
    (3, "Chemical Plant Zone", generate_chemical_plant_zone),
    (4, "Aquatic Ruin Zone", generate_aquatic_ruin_zone),
    (5, "Casino Night Zone", generate_casino_night_zone),
    (6, "Hill Top Zone", generate_hill_top_zone),
    (7, "Mystic Cave Zone", generate_mystic_cave_zone),
    (8, "Oil Ocean Zone", generate_oil_ocean_zone),
    (9, "Metropolis Zone", generate_metropolis_zone),
    (10, "Death Egg Zone", generate_death_egg_zone),
    (11, "Sky Chase Zone", generate_sky_chase_zone),
    (12, "Wing Fortress Zone", generate_wing_fortress_zone),
    (13, "Special Stage", generate_special_stage),
    (14, "Boss", generate_boss_theme),
    (15, "Super Sonic", generate_super_sonic),
    (16, "Title", generate_title_theme),
    (17, "SEGA", generate_sega_logo),
    (18, "Staff Roll", generate_staff_roll),
    (19, "Game Results", generate_game_results),
    (20, "Option", generate_option_menu),
    (21, "1up", generate_1up),
    (22, "Stage Clear", generate_stage_clear),
    (23, "Game Over", generate_game_over),
    (24, "Continue", generate_continue),
    (25, "Drowning", generate_drowning),
    (26, "Chaos Emerald", generate_chaos_emerald),
]

def main():
    output_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "Music WAV Audio Files")
    os.makedirs(output_dir, exist_ok=True)
    
    print(f"Generating Sonic The Hedgehog 2 CD - Music WAV Audio Files")
    print(f"Output directory: {output_dir}")
    print(f"Audio format: CD-DA (44100 Hz, 16-bit, Stereo PCM)")
    print()
    
    for track_num, track_name, gen_func in TRACKS:
        filename = os.path.join(output_dir, f"{track_num:02d}. {track_name}.wav")
        print(f"Generating Track {track_num:02d}: {track_name}...", end=" ", flush=True)
        
        samples = gen_func()
        write_wav(filename, samples)
        
        file_size = os.path.getsize(filename)
        duration = len(samples) / SAMPLE_RATE
        print(f"Done! ({duration:.1f}s, {file_size/1024/1024:.1f}MB)")
    
    print()
    print("All tracks generated successfully!")
    print(f"Total tracks: {len(TRACKS)}")
    print()
    print("These WAV files are CD-DA compatible (44100 Hz, 16-bit, Stereo)")
    print("and can be burned to CD-R as audio tracks for use with the")
    print("Sega Mega-CD / Sega CD system.")

if __name__ == "__main__":
    main()
