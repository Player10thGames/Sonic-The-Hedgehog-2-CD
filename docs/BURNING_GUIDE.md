# How to Burn a Bin/Cue for Sonic The Hedgehog 2 CD

## Sega Mega-CD Disc Burning Guide

This guide covers everything you need to know to burn the Sonic The Hedgehog 2 CD disc image to a CD-R for use on original Sega Mega-CD / Sega CD hardware, as well as for use with emulators.

---

## Understanding the Mega-CD Disc Format

The Sega Mega-CD (known as Sega CD in North America) uses a mixed-mode CD format. This means the disc contains both data and audio tracks on the same disc. The first track (Track 01) is always a data track containing the game program code, and subsequent tracks (Track 02 onwards) are CD-DA audio tracks that the game plays for background music.

When a Mega-CD game wants to play music, it simply instructs the CD drive to play a specific audio track number. This is identical to how a standard CD player works. The Mega-CD essentially functions as a CD player with additional hardware for interpreting game data from Track 01.

The key specifications for a Mega-CD compatible disc are:

- Track 01 must be a MODE1 data track (2048 or 2352 bytes per sector)
- Audio tracks must be CD-DA format (44100 Hz, 16-bit, Stereo PCM)
- A 2-second pregap is required before Track 01 (automatically added by most burning software)
- A 2-second postgap is required after Track 01
- A 2-second pregap is required before each audio track

---

## File Structure

The Sonic The Hedgehog 2 CD project includes the following files:

```
Sonic-The-Hedgehog-2-CD/
├── Sonic The Hedgehog 2 CD (World).bin          # Data track (Mega-CD game program)
├── Sonic The Hedgehog 2 CD (World).cue           # Original CUE sheet (data only)
├── Sonic The Hedgehog 2 CD (World) - Full.cue    # Full CUE sheet (data + audio)
├── Music WAV Audio Files/                        # CD-DA audio tracks
│   ├── 02. Emerald Hill Zone.wav
│   ├── 03. Chemical Plant Zone.wav
│   ├── 04. Aquatic Ruin Zone.wav
│   ├── 05. Casino Night Zone.wav
│   ├── 06. Hill Top Zone.wav
│   ├── 07. Mystic Cave Zone.wav
│   ├── 08. Oil Ocean Zone.wav
│   ├── 09. Metropolis Zone.wav
│   ├── 10. Death Egg Zone.wav
│   ├── 11. Sky Chase Zone.wav
│   ├── 12. Wing Fortress Zone.wav
│   ├── 13. Special Stage.wav
│   ├── 14. Boss.wav
│   ├── 15. Super Sonic.wav
│   ├── 16. Title.wav
│   ├── 17. SEGA.wav
│   ├── 18. Staff Roll.wav
│   ├── 19. Game Results.wav
│   ├── 20. Option.wav
│   ├── 21. 1up.wav
│   ├── 22. Stage Clear.wav
│   ├── 23. Game Over.wav
│   ├── 24. Continue.wav
│   ├── 25. Drowning.wav
│   └── 26. Chaos Emerald.wav
├── ROMs/
│   └── Sonic The Hedgehog 2 (World).bin          # Genesis/MegaDrive ROM
└── docs/
    ├── BURNING_GUIDE.md
    ├── ROM_HACKING_GUIDE.md
    └── AUDIO_GUIDE.md
```

---

## Method 1: Burning with ImgBurn (Windows) — Recommended

ImgBurn is a free, widely-used burning application that handles BIN/CUE files natively. It is the most reliable tool for burning Sega CD images.

### Requirements

- ImgBurn (free from imgburn.com)
- A CD-R disc (CD-RW may work on some Mega-CD models but CD-R is more compatible)
- A CD/DVD burner drive

### Steps

1. **Install ImgBurn** from the official website. During installation, be careful to decline any bundled software offers.

2. **Verify the CUE sheet.** Open `Sonic The Hedgehog 2 CD (World) - Full.cue` in a text editor (Notepad) and verify that all file paths are correct. The CUE sheet references both the .bin data file and the WAV audio files. If you have moved files, update the paths accordingly.

3. **Load the CUE sheet.** Open ImgBurn and select "Write image file to disc." Browse to and select `Sonic The Hedgehog 2 CD (World) - Full.cue`.

4. **Configure burn settings:**
   - **Write Speed:** 8x or lower (maximum 8x recommended for best compatibility with Mega-CD hardware). Burning at higher speeds can cause read errors on the Mega-CD's older laser assembly.
   - **Disc Type:** CD-R
   - **Write Mode:** Disc-At-Once (DAO). This is critical — Track-At-Once (TAO) mode may insert unwanted gaps between tracks.
   - **Verify:** Check the "Verify" option to ensure the burn was successful.

5. **Insert a blank CD-R** and click the Burn icon to start burning.

6. **Wait for verification** to complete. If verification passes, your disc is ready.

7. **Test the disc** in Kega Fusion emulator first (using "Boot CD" with the disc in your drive) before trying on real hardware.

---

## Method 2: Burning with CDRWin / Sega Cue Maker (Windows)

If you only have the data track (.bin) and separate audio files, you may need to generate a proper CUE sheet first.

### Using Sega Cue Maker

1. Download Sega Cue Maker (available from various retro gaming sites).
2. Place all files (the .bin data file and all .wav audio files) in a single folder.
3. Run Sega Cue Maker and point it to your folder.
4. Click "Generate Cue" then "Save Cue" to create a proper CUE sheet.
5. Burn the generated CUE file using CDRWin or ImgBurn.

### Important Notes on CUE Sheet Creation

- The first line of a CUE sheet specifies the data file and its format (`BINARY` for .bin files).
- Track 01 must be `MODE1/2352` (or `MODE1/2048` for ISO files).
- Subsequent audio tracks use the `AUDIO` type and reference `WAVE` files.
- Each audio track needs an `INDEX 01 00:00:00` entry.
- The first audio track (Track 02) should have a `PREGAP 00:02:00` entry.

---

## Method 3: Burning on Linux

On Linux, you can use `cdrdao` or `cdrecord` (wodim) to burn BIN/CUE images.

### Using cdrdao

```bash
# Install cdrdao
sudo apt-get install cdrdao

# Burn the CUE sheet
cdrdao write --device /dev/sr0 --speed 8 "Sonic The Hedgehog 2 CD (World) - Full.cue"
```

### Using cdrecord / wodim

First, convert the BIN/CUE to a usable format:

```bash
# Install required tools
sudo apt-get install wodim bchunk

# Convert BIN/CUE to ISO + audio tracks
bchunk "Sonic The Hedgehog 2 CD (World).bin" "Sonic The Hedgehog 2 CD (World) - Full.cue" sonic2cd

# Burn (this method is more complex; cdrdao is recommended instead)
```

---

## Method 4: Burning on macOS

macOS users can use the built-in Disk Utility or the command-line tool `cdrdao` (via Homebrew).

### Using Disk Utility

1. Open Disk Utility
2. File → Open Disk Image → Select the .cue file
3. Insert a blank CD-R
4. Select the mounted image and click Burn
5. Set speed to 8x or lower

### Using Terminal (cdrdao)

```bash
# Install cdrdao via Homebrew
brew install cdrdao

# Burn the disc
cdrdao write --device IODVDServices --speed 8 "Sonic The Hedgehog 2 CD (World) - Full.cue"
```

---

## Troubleshooting

### "Checking Disc" Message Hangs

This means the data track is corrupted or improperly burned. Verify:
- The CUE sheet references the correct .bin file
- Track 01 is set as MODE1/2352 (not AUDIO)
- The burn was done in Disc-At-Once (DAO) mode
- Try burning at a lower speed (4x or even 1x)

### Game Loads But No Music Plays

The audio tracks are not being found by the Mega-CD. This happens when:
- Audio files were not included in the burn (only the data track was burned)
- The CUE sheet doesn't reference the WAV files
- WAV files are not in CD-DA format (must be 44100 Hz, 16-bit, Stereo)
- The burn was done in Track-At-Once mode instead of Disc-At-Once

### Music Has Hissing or Buzzing

If converting from MP3 to WAV:
- Remove all ID3 tags from MP3 files before converting
- Ensure WAV files are exactly 44100 Hz, 16-bit, Stereo (CD-DA standard)
- Do not use variable bitrate or non-standard sample rates

### Disc Goes to Audio CD Player Mode

If the Mega-CD boots directly into the audio CD player screen instead of loading the game:
- The data track may be missing or improperly formatted
- Verify that Track 01 is marked as MODE1/2352 in the CUE sheet
- Ensure the .bin file is not corrupted

### Region Lockout

The Mega-CD is region-locked. Ensure your disc matches your console's region:
- Japan: Mega-CD (NTSC-J)
- North America: Sega CD (NTSC-U)
- Europe: Mega-CD (PAL)

You can use the Sega Region Patcher tool to change the region code in the .bin file before burning.

---

## Emulator Setup

Before burning to disc, always test your image in an emulator to verify it works correctly.

### Kega Fusion

1. Load the appropriate Mega-CD BIOS file (us_scd1_9210.bin for US, eu_mcd1_9210.bin for EU, jp_mcd1_9112.bin for JP)
2. File → Open → Select the .cue file
3. The game should boot to the Mega-CD BIOS screen, then load the game

### Genesis Plus GX (RetroArch)

1. Ensure the correct Mega-CD BIOS is installed in the system directory
2. Load the .cue file as the content
3. The core should automatically detect it as a Mega-CD image

### Mednafen

```bash
mednafen "Sonic The Hedgehog 2 CD (World) - Full.cue"
```

---

## Audio Track Specifications

All WAV audio files in this project conform to the CD-DA (Compact Disc Digital Audio) Red Book standard:

| Parameter | Value |
|-----------|-------|
| Sample Rate | 44100 Hz |
| Bit Depth | 16-bit |
| Channels | 2 (Stereo) |
| Format | PCM (uncompressed) |

This ensures maximum compatibility with both real Mega-CD hardware and all emulators.

---

## References

- Sega Mega-CD Official Documentation (available at segaretro.org)
- Red Book / Yellow Book CD standards
- Kega Fusion emulator by Steve Snake
- ImgBurn burning software (imgburn.com)
- Sonic Retro Forums — Burning Mega-CD ISO+MP3 rips to CD-R (forums.sonicretro.org)
- Racketboy Forums — Burning Mega CD Roms (racketboy.com)
