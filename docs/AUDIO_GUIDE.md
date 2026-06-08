# Sonic The Hedgehog 2 CD — Music WAV Audio Files Guide

## Sega Mega-CD Audio Track Reference

This document describes the music WAV audio files included in the Sonic The Hedgehog 2 CD project, their format specifications, and how they integrate with the Mega-CD disc system.

---

## Audio Format Specifications

All WAV audio files in this project conform to the **CD-DA (Compact Disc Digital Audio) Red Book standard**, which is required for proper playback on the Sega Mega-CD system:

| Parameter | Specification |
|-----------|--------------|
| Format | WAV (Waveform Audio File Format) |
| Encoding | PCM (Pulse-Code Modulation), uncompressed |
| Sample Rate | 44100 Hz |
| Bit Depth | 16-bit |
| Channels | 2 (Stereo) |
| Byte Order | Little-endian (RIFF WAV standard) |

These specifications match exactly what the Mega-CD hardware expects from audio CD tracks. Any deviation from these settings (wrong sample rate, mono instead of stereo, 24-bit instead of 16-bit, etc.) will result in playback errors or silence on real hardware.

---

## Track Listing

The Sonic The Hedgehog 2 CD disc contains 26 tracks total. Track 01 is the data track containing the game program. Tracks 02 through 26 are CD-DA audio tracks.

### Zone Music

| Track | File Name | Description | BPM |
|-------|-----------|-------------|-----|
| 02 | Emerald Hill Zone.wav | The iconic opening zone — bright, energetic, and optimistic. The first zone players experience in Sonic 2, setting the tone for the entire adventure. | 150 |
| 03 | Chemical Plant Zone.wav | Fast-paced, techy industrial theme reflecting the dangerous chemical factory setting. | 160 |
| 04 | Aquatic Ruin Zone.wav | Mysterious, water-themed melody with an ancient ruins atmosphere. | 138 |
| 05 | Casino Night Zone.wav | Jazzy, upbeat pinball-inspired theme capturing the excitement of a neon-lit casino. | 140 |
| 06 | Hill Top Zone.wav | Adventurous, sweeping mountain theme with a sense of exploration and wonder. | 130 |
| 07 | Mystic Cave Zone.wav | Dark, foreboding underground theme. One of the most recognizable melodies in Sonic 2. | 120 |
| 08 | Oil Ocean Zone.wav | Middle-eastern flavored industrial theme with distinctive melodic intervals. | 125 |
| 09 | Metropolis Zone.wav | Heavy, mechanical industrial theme befitting Robotnik's factory fortress. | 135 |
| 10 | Death Egg Zone.wav | Dark, ominous final zone theme for the ultimate confrontation. | 128 |

### Zone Music (2-Player Versions)

The Sonic 2 CD includes the split-screen 2-player variations as separate CD-DA tracks, providing higher quality than the Genesis FM synthesis:

| Track | File Name | Description |
|-------|-----------|-------------|
| 11 | Sky Chase Zone.wav | Calm, soaring sky-flying theme as Sonic rides the biplane. |
| 12 | Wing Fortress Zone.wav | Tense, airborne battleship theme with urgent undertones. |

### Special Music

| Track | File Name | Description |
|-------|-----------|-------------|
| 13 | Special Stage.wav | Psychedelic, fast-paced half-pipe theme for Chaos Emerald collection. |
| 14 | Boss.wav | Intense, urgent boss battle theme. |
| 15 | Super Sonic.wav | Triumphant, powerful theme playing during Super Sonic transformation. |

### Menu and System Music

| Track | File Name | Description |
|-------|-----------|-------------|
| 16 | Title.wav | Title screen theme. |
| 17 | SEGA.wav | SEGA logo jingle. |
| 18 | Staff Roll.wav | Ending credits theme. |
| 19 | Game Results.wav | Results screen theme. |
| 20 | Option.wav | Options menu theme. |

### Jingles

| Track | File Name | Description |
|-------|-----------|-------------|
| 21 | 1up.wav | Extra life jingle. |
| 22 | Stage Clear.wav | Act completion jingle. |
| 23 | Game Over.wav | Game over jingle. |
| 24 | Continue.wav | Continue screen jingle. |
| 25 | Drowning.wav | Drowning warning alarm. |
| 26 | Chaos Emerald.wav | Chaos Emerald collection jingle. |

---

## Converting Audio Files for Mega-CD Use

### From MP3 to WAV

If you have MP3 versions of the soundtrack, you must convert them to CD-DA WAV format:

```bash
# Using ffmpeg (Linux/macOS/Windows)
ffmpeg -i "input.mp3" -acodec pcm_s16le -ar 44100 -ac 2 "output.wav"
```

**Critical steps:**
1. Remove ID3 tags from MP3 files before converting (they can cause issues)
2. Ensure the output is exactly 44100 Hz, 16-bit, Stereo
3. Do not normalize or apply any audio effects during conversion
4. Name the output files sequentially (02.wav, 03.wav, etc.)

### From FLAC to WAV

```bash
# Using ffmpeg
ffmpeg -i "input.flac" -acodec pcm_s16le -ar 44100 -ac 2 "output.wav"
```

### From OGG to WAV

```bash
# Using ffmpeg
ffmpeg -i "input.ogg" -acodec pcm_s16le -ar 44100 -ac 2 "output.wav"
```

### Batch Conversion

To convert all audio files in a directory:

```bash
# Convert all MP3 files to CD-DA WAV
for f in *.mp3; do
    ffmpeg -i "$f" -acodec pcm_s16le -ar 44100 -ac 2 "${f%.mp3}.wav"
done
```

---

## CUE Sheet Audio Track Configuration

The CUE sheet tells the burning software and emulators how to arrange the data and audio tracks on the disc. Here is the proper format for including WAV audio tracks:

```
FILE "Sonic The Hedgehog 2 CD (World).bin" BINARY
  TRACK 01 MODE1/2352
    INDEX 01 00:00:00
    POSTGAP 00:02:00
FILE "Music WAV Audio Files/02. Emerald Hill Zone.wav" WAVE
  TRACK 02 AUDIO
    PREGAP 00:02:00
    INDEX 01 00:00:00
FILE "Music WAV Audio Files/03. Chemical Plant Zone.wav" WAVE
  TRACK 03 AUDIO
    INDEX 01 00:00:00
...
```

### Key Points:

- **POSTGAP on Track 01** — A 2-second postgap is required after the data track per the Yellow Book CD standard
- **PREGAP on Track 02** — The first audio track needs a 2-second pregap. Subsequent audio tracks can optionally have a PREGAP entry
- **FILE type for WAV** — Use `WAVE` (not `BINARY` or `MP3`) for WAV audio files
- **TRACK type** — Audio tracks must be declared as `AUDIO`
- **INDEX 01** — Always set to `00:00:00` for each track (this means the track starts at the beginning of the referenced file)

---

## Emulator Audio Configuration

### Kega Fusion

Kega Fusion supports CD-DA audio natively when loading BIN/CUE images. No special configuration is needed — simply load the CUE file and the emulator will play the audio tracks automatically.

### Genesis Plus GX

Genesis Plus GX has excellent CD-DA support. Ensure the CUE file references WAV files with correct paths. If using ISO/MP3 rips, convert MP3s to WAV first for best compatibility.

### Mednafen

Mednafen requires the CUE sheet to be properly formatted. WAV audio is supported natively. Load the CUE file directly.

---

## Audio Quality Notes

### Original Genesis FM Synthesis vs. CD-DA

The original Sonic 2 on Genesis uses the YM2612 FM synthesis chip for music. This produces a distinctive "synth" sound characteristic of the Genesis. The Mega-CD version replaces this with CD-DA audio tracks, offering:

- **Wider frequency response** — CD-DA covers 20Hz to 20kHz, while FM synthesis is more limited
- **Full stereo separation** — CD-DA provides true stereo imaging
- **No channel limitations** — FM synthesis is limited to 6 channels; CD-DA has no such restriction
- **Real instrument samples** — CD-DA can use recorded instruments instead of synthesized approximations
- **Dynamic range** — CD-DA provides 96dB of dynamic range vs. FM synthesis's more limited range

### The Sonic 2 CD Remix Project

The most well-known implementation of Sonic 2 with CD audio is "Sonic 2 CD Remix" by Pacca, showcased at the Sonic Hacking Contest (SHC2021). This hack features:

- Time travel mechanics from Sonic CD
- Multiple character options (Sonic, Tails, Knuckles, Amy, Metal Sonic)
- Multiple music playlists including CD-DA audio
- Custom shields and abilities
- New level layouts designed for exploration

---

## Creating Custom Audio Tracks

To create your own CD-DA audio tracks for a Sonic 2 CD hack:

1. **Compose or remix your music** using any DAW (FL Studio, Audacity, etc.)
2. **Export as WAV** at 44100 Hz, 16-bit, Stereo
3. **Name files sequentially** matching the track numbers in the CUE sheet
4. **Ensure appropriate duration** — CD-DA tracks should be at least 4 seconds (150 sectors)
5. **Update the CUE sheet** to reference your new audio files
6. **Test in an emulator** before burning to disc

### Recommended Tools for Audio Creation

- **Audacity** — Free, open-source audio editor (audacityteam.org)
- **FL Studio** — Professional DAW with extensive features
- **DefleMask** — Chiptune tracker that supports Genesis YM2612 emulation
- **Bassoon Tracker** — Web-based chiptune tracker
- **VGAudio** — Command-line tool for converting between video game audio formats

---

## References

- Internet Archive — Sonic the Hedgehog 2 Full Soundtrack (FLAC) by drsPascal (archive.org/details/SonicTheHedgehog2)
- Sonic Retro Forums — Custom Sonic CD Soundtrack discussions
- Red Book CD-DA Standard (IEC 60908)
- Yellow Book CD-ROM Standard (ISO/IEC 10149)
