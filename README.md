# Sonic The Hedgehog 2 CD

**A Sega Mega-CD Port of Sonic The Hedgehog 2 for Sega Genesis/MegaDrive**

This ROM hack is a brand new Sega Mega-CD game based on Sonic The Hedgehog 2, bringing CD-quality audio and Mega-CD enhancements to the classic Genesis title.

---

## Project Contents

### Mega-CD Disc Image
- `Sonic The Hedgehog 2 CD (World).bin` — Data track (Mega-CD game program)
- `Sonic The Hedgehog 2 CD (World).cue` — CUE sheet (data track only)
- `Sonic The Hedgehog 2 CD (World) - Full.cue` — Full CUE sheet (data + 25 audio tracks)

### ROMs
- `ROMs/Sonic The Hedgehog 2 (World).bin` — Sonic The Hedgehog 2 ROM for Sega Genesis/MegaDrive (512KB, GM 00001051-00)

### Music WAV Audio Files (CD-DA for Mega-CD)
All audio files are in CD-DA format: **44100 Hz, 16-bit, Stereo PCM**

| Track | File | Zone/Description |
|-------|------|------------------|
| 02 | Emerald Hill Zone.wav | Opening zone theme |
| 03 | Chemical Plant Zone.wav | Industrial zone theme |
| 04 | Aquatic Ruin Zone.wav | Water ruins theme |
| 05 | Casino Night Zone.wav | Casino/pinball theme |
| 06 | Hill Top Zone.wav | Mountain adventure theme |
| 07 | Mystic Cave Zone.wav | Underground cave theme |
| 08 | Oil Ocean Zone.wav | Desert oil field theme |
| 09 | Metropolis Zone.wav | Factory zone theme |
| 10 | Death Egg Zone.wav | Final zone theme |
| 11 | Sky Chase Zone.wav | Sky riding theme |
| 12 | Wing Fortress Zone.wav | Air battleship theme |
| 13 | Special Stage.wav | Half-pipe special stage |
| 14 | Boss.wav | Boss battle theme |
| 15 | Super Sonic.wav | Super Sonic theme |
| 16 | Title.wav | Title screen |
| 17 | SEGA.wav | SEGA logo jingle |
| 18 | Staff Roll.wav | Ending credits |
| 19 | Game Results.wav | Results screen |
| 20 | Option.wav | Options menu |
| 21 | 1up.wav | Extra life jingle |
| 22 | Stage Clear.wav | Act clear jingle |
| 23 | Game Over.wav | Game over jingle |
| 24 | Continue.wav | Continue screen |
| 25 | Drowning.wav | Drowning warning |
| 26 | Chaos Emerald.wav | Emerald collection |

### Documentation
- `docs/BURNING_GUIDE.md` — How to burn the Bin/Cue to CD-R for Sega Mega-CD
- `docs/ROM_HACKING_GUIDE.md` — ROM hacking guide for Genesis/MegaDrive & Mega-CD port
- `docs/AUDIO_GUIDE.md` — Music WAV audio files reference and conversion guide

---

## How to Burn a Bin/Cue for Sonic The Hedgehog 2 CD

### Quick Start (ImgBurn — Windows)

1. Open ImgBurn and select **Write image file to disc**
2. Load `Sonic The Hedgehog 2 CD (World) - Full.cue`
3. Set burn speed to **8x or lower** (critical for Mega-CD compatibility)
4. Set write mode to **Disc-At-Once (DAO)**
5. Insert a blank CD-R and burn
6. Test in Kega Fusion emulator before trying on real hardware

### Quick Start (Linux — cdrdao)

```bash
cdrdao write --device /dev/sr0 --speed 8 "Sonic The Hedgehog 2 CD (World) - Full.cue"
```

> **Important:** Always burn in Disc-At-Once (DAO) mode at 8x speed or lower. Track-At-Once mode may insert gaps that break audio playback on the Mega-CD.

See `docs/BURNING_GUIDE.md` for the complete guide with troubleshooting.

---

## Emulator Setup

### Kega Fusion
1. Load the appropriate Mega-CD BIOS file
2. Open the `.cue` file (File → Open)
3. The game should boot to the Mega-CD BIOS screen

### Genesis Plus GX (RetroArch)
1. Install the Mega-CD BIOS in the system directory
2. Load the `.cue` file as content with the Genesis Plus GX core

### Mednafen
```bash
mednafen "Sonic The Hedgehog 2 CD (World) - Full.cue"
```

---

## ROM Hacking

The `ROMs/Sonic The Hedgehog 2 (World).bin` file is a standard Genesis/MegaDrive ROM that can be used with disassembly tools, level editors, and flash cartridges. The ROM includes a valid Sega header:

- **Console:** SEGA MEGA DRIVE
- **Game:** SONIC THE HEDGEHOG 2
- **Serial:** GM 00001051-00
- **Copyright:** (C)SEGA 1992.SEP
- **Region:** JUE (Japan/US/Europe)
- **Size:** 512KB

See `docs/ROM_HACKING_GUIDE.md` for detailed ROM hacking instructions and Mega-CD port development information.

---

## Audio Track Format

All WAV audio files use CD-DA (Red Book) specifications:

- **Sample Rate:** 44100 Hz
- **Bit Depth:** 16-bit
- **Channels:** 2 (Stereo)
- **Encoding:** PCM (uncompressed)

This ensures maximum compatibility with real Mega-CD hardware and all emulators.

See `docs/AUDIO_GUIDE.md` for the complete audio reference, conversion instructions, and custom audio creation guide.

---

## Credits

- **Original Game:** Sonic Team / Sega Technical Institute (1992)
- **Soundtrack:** Masato Nakamura / Yukifumi Makino
- **Mega-CD Port:** Player10thGames
- **Sonic 2 CD Remix (Reference):** Pacca (SHC2021)

---

## License

This project is for educational and preservation purposes. Sonic The Hedgehog 2 is © SEGA. All rights reserved by their respective owners.
