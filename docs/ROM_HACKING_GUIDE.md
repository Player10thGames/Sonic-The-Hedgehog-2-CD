# Sonic The Hedgehog 2 ROM Hacking Guide

## Sega Genesis/MegaDrive & Mega-CD Port Development

This document covers ROM hacking techniques for Sonic The Hedgehog 2 on the Sega Genesis/MegaDrive, with specific focus on the Sonic The Hedgehog 2 CD port for the Sega Mega-CD.

---

## Overview

Sonic The Hedgehog 2 CD is a ROM hack that transforms the original Sonic 2 Genesis cartridge game into a Sega Mega-CD disc release. The Mega-CD version leverages the CD-ROM drive for CD-DA audio playback, providing vastly superior music quality compared to the Genesis YM2612/FM synthesizer chip. This project combines the original Sonic 2 game code with remastered audio tracks that play from the Mega-CD disc.

---

## ROM Format Information

### Genesis/MegaDrive ROM Formats

The Sega Genesis/MegaDrive uses several ROM format variations that hackers should understand:

| Format | Description | Size |
|--------|-------------|------|
| .bin (Binary) | Raw binary ROM dump, interleaved format. Most common and universally compatible. | 512KB - 4MB |
| .md | Same as .bin but with a different extension. Common in Europe. | 512KB - 4MB |
| .smd (Super Magic Drive) | Interleaved format with a 512-byte header. Used by the Super Magic Drive copier. | 512-byte header + ROM data |
| .gen | Another extension for .bin format ROMs. Common in North America. | Same as .bin |

### The Sonic 2 ROM Header

Every Genesis ROM has a header starting at offset 0x100 (256 bytes into the file). The header contains critical information:

| Offset | Size | Description | Sonic 2 Value |
|--------|------|-------------|---------------|
| 0x100 | 16 | Console name | "SEGA MEGA DRIVE " or "SEGA GENESIS    " |
| 0x110 | 16 | Copyright | "(C)SEGA 1992.SEP" |
| 0x120 | 48 | Domestic game name | "SONIC THE HEDGEHOG 2" |
| 0x150 | 48 | Overseas game name | "SONIC THE HEDGEHOG 2" |
| 0x180 | 14 | Serial number | "GM 00001051-00" |
| 0x1A0 | 4 | ROM start address | 0x00000000 |
| 0x1A4 | 4 | ROM end address | Varies by ROM size |
| 0x1A8 | 4 | RAM start address | 0x00FF0000 |
| 0x1AC | 4 | RAM end address | 0x00FFFFFF |
| 0x1B0 | 12 | SRAM info | Empty (no SRAM in Sonic 2) |
| 0x1F0 | 16 | Region codes | "JUE" (Japan/US/Europe) |

### ROM Sizes

The standard Sonic The Hedgehog 2 ROM is 512KB (524,288 bytes), or 2 megabits. Some ROM hacks expand this to 1MB or 2MB to accommodate additional content.

---

## Converting Between ROM Formats

### SMD to BIN Conversion

The SMD format has a 512-byte header followed by interleaved data. To convert SMD to BIN:

1. Remove the first 512 bytes (the SMD header)
2. De-interleave the remaining data: the ROM data alternates between even and odd bytes in 16KB blocks

This can be done with tools like:
- **convrom** (command-line tool)
- **ROM Converter** (Windows GUI)
- **Python scripts** available on Sonic Retro

### BIN to SMD Conversion

Reverse the process:
1. Add a 512-byte header
2. Interleave the data in 16KB blocks

---

## ROM Hacking Tools

### Disassembly and Assembly

The Sonic 2 disassembly is the foundation of most ROM hacks. It converts the binary ROM back into readable 68000 assembly source code.

- **Sonic 2 Disassembly** — Available from Sonic Retro's GitHub. The disassembly allows you to modify the game's code, art, level layouts, and music, then reassemble it into a new ROM.
- **ASM68K** — The primary assembler used for Sonic 2 disassembly projects. Produces accurate binary output.
- **SNASM68K** — Alternative assembler with some additional features.

### Graphics and Art Editing

- **SonED2** — The primary level editor for Sonic 2. Allows editing of level layouts, object placements, palettes, and art tiles.
- **Tile Layer Pro** — A tile editor for viewing and modifying Genesis VRAM pattern data.
- **Genecyst** — Debugger with VRAM viewer for examining graphics at runtime.

### Music and Sound Editing

- **Sonic 2 Music Editor** — Allows modification of the YM2612/FM music tracks.
- **SMPS (Sound Music Player System)** — The sound driver used by Sonic 2. Understanding SMPS is essential for music hacking.
- **DAC Driver** — The PCM sample playback system used for drum sounds.

### Palette Editing

- **SonED2** — Includes palette editing capabilities.
- **Hex Editor** — Palettes can be directly edited in the ROM at specific offsets.

---

## Sonic 2 CD Port: Mega-CD Architecture

### How the Mega-CD Works with Sonic 2

The Mega-CD adds significant hardware to the Genesis:

- **Sub CPU** — An additional Motorola 68000 CPU running at 12.5 MHz (faster than the Genesis's 7.67 MHz Main CPU)
- **PRG RAM** — 512KB of program RAM for the Sub CPU
- **Word RAM** — 256KB of shared memory between the Main and Sub CPUs
- **CD-ROM Drive** — 1x speed CD-ROM drive for data and audio
- **PCM Audio** — Additional PCM sound chip with 8 channels
- **Gate Array (ASIC)** — Manages communication between CPUs and provides hardware rotation/scaling

### The IP and SP Programs

A Mega-CD disc contains two bootstrap programs in the first 16 sectors (32KB):

1. **IP (Initial Program)** — Runs on the Main CPU (Genesis side). Loaded into Work RAM.
2. **SP (System Program)** — Runs on the Sub CPU (Mega-CD side). Loaded into PRG RAM.

The IP handles the main game logic and sends commands to the SP. The SP manages disc access, audio playback, and Mega-CD hardware.

### CD-DA Audio Playback

The primary advantage of the Mega-CD port is CD-DA audio. To play a CD audio track:

1. The Main CPU sends a command to the Sub CPU requesting audio track playback
2. The Sub CPU issues a CDD (CD Drive) command to start playing the track
3. The Mega-CD's audio output is mixed with the Genesis's YM2612 audio
4. The game can switch between YM2612 music and CD-DA music at any time

### Sega CD Mode 1

Sonic 2 CD Remix by Pacca implements Sega CD Mode 1, which allows the Genesis cartridge game to run while the Sega CD add-on provides CD audio playback. This is a sophisticated technique that requires:

- Custom initialization code for the Mega-CD Sub CPU
- Communication between the cartridge ROM and the Mega-CD BIOS
- Audio track management that coordinates with the game's level loading

---

## Creating a Mega-CD Disc Image

### Building the ISO

To create a Mega-CD compatible disc image from your ROM hack:

1. **Prepare the IP and SP programs** — These must fit within 32KB combined. They handle disc initialization and audio playback commands.

2. **Create the disc filesystem** — Use `mkisofs` to create an ISO image:

```bash
mkisofs -iso-level 1 -o game.iso -V "SONIC2CD" disc_root/
```

3. **Build the boot sector** — The first 32KB must contain the IP and SP programs with the proper Sega CD header.

4. **Add audio tracks** — Append CD-DA audio tracks after the data track.

5. **Create the CUE sheet** — Write a CUE sheet that maps all tracks:

```
FILE "game.bin" BINARY
  TRACK 01 MODE1/2352
    INDEX 01 00:00:00
    POSTGAP 00:02:00
FILE "track02.wav" WAVE
  TRACK 02 AUDIO
    PREGAP 00:02:00
    INDEX 01 00:00:00
FILE "track03.wav" WAVE
  TRACK 03 AUDIO
    INDEX 01 00:00:00
...
```

### The mkisofs Approach (Linux)

A complete build pipeline might look like:

```bash
# Create disc directory structure
mkdir -p out/disc

# Copy your game data files
cp build/ROM.BIN out/disc/

# Create the ISO
mkisofs -iso-level 1 -o out/game.iso -V "SONIC2CD" out/disc/

# Combine IP/SP boot program with ISO
cat boot.bin out/game.iso > out/game.bin

# Create CUE sheet (manual or scripted)
python3 make_cue.py > out/game.cue
```

---

## ROM Hacking Best Practices

1. **Always work from the disassembly** — Binary hacking (direct hex editing of the ROM) is fragile and error-prone. The disassembly gives you readable, maintainable code.

2. **Version control** — Use Git to track all changes. This allows you to revert mistakes and collaborate with others.

3. **Test frequently** — After each significant change, test the ROM in an emulator to verify functionality.

4. **Test on real hardware** — Some bugs only appear on actual Genesis hardware. Use a flash cartridge (like Mega EverDrive) for testing.

5. **Document your changes** — Add comments in your assembly code explaining what each modification does and why.

6. **Respect the original code** — When possible, extend rather than replace existing code. This makes debugging easier.

7. **Mind the limits** — The Genesis has limited VRAM, RAM, and ROM space. Optimizations are often necessary for larger hacks.

---

## Resources

- **Sonic Retro** (sonicretro.org) — The primary community for Sonic ROM hacking
- **Sonic 2 Disassembly** (github.com/sonicretro/s2disasm) — Complete Sonic 2 source code
- **Sega Retro** (segaretro.org) — Technical documentation and hardware specs
- **SpritesMind** (gendev.spritesmind.net) — Mega Drive/Genesis development community
- **SHC (Sonic Hacking Contest)** (sonichacking.org) — Annual Sonic ROM hacking showcase
- **Sonic 2 CD Remix by Pacca** — The most comprehensive Sonic 2 CD hack, featuring time travel, multiple characters, and CD audio
- **Mega CD Official Documentation** — Available at segaretro.org/Mega-CD_official_documentation
