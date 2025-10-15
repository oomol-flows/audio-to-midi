# Audio to MIDI Converter

A powerful OOMOL workflow project that transforms audio recordings into MIDI files using artificial intelligence.

## What Does This Do?

This project allows you to convert audio files (like MP3s, WAVs, and other formats) into MIDI files. MIDI files are musical notation that computers can understand - they contain information about which notes were played, when, and for how long.

**Real-world use cases:**
- Create sheet music from audio recordings
- Extract melodies from songs for remixing
- Transcribe instrument performances into playable MIDI
- Analyze musical compositions programmatically
- Generate backing tracks or study materials

## Available Blocks

### Audio to MIDI Block

**What it does:** Converts audio files containing musical performances into MIDI notation.

**Best for:**
- Single instrument recordings (piano, guitar, flute, etc.)
- Vocals or melodic lines
- Polyphonic music (multiple notes at once)

**Inputs:**

| Parameter | Description | When to Use |
|-----------|-------------|-------------|
| **Audio File** | Your audio file (MP3, WAV, FLAC, OGG, M4A) | Always required - select your recording |
| **Onset Threshold** | How sensitive to detect new notes (0.0-1.0) | Higher values (0.6-0.8) = detect only clear notes<br>Lower values (0.3-0.4) = detect subtle notes |
| **Frame Threshold** | How much energy needed to continue a note (0.0-1.0) | Higher values = shorter notes<br>Lower values = longer, sustained notes |
| **Minimum Note Length** | Shortest note duration in seconds | Filter out very brief notes (default: 0.127s) |
| **Minimum Frequency** | Lowest pitch to detect in Hz | Set to ignore bass frequencies (e.g., 200 Hz) |
| **Maximum Frequency** | Highest pitch to detect in Hz | Set to ignore high frequencies (e.g., 2000 Hz) |

**Outputs:**

| Output | Description |
|--------|-------------|
| **MIDI File** | Path to the generated MIDI file you can open in music software |
| **Note Count** | Total number of musical notes detected in the audio |

**Tips for Best Results:**
- Use clean recordings with minimal background noise
- Single instrument recordings work better than full mixes
- Start with default settings, then adjust thresholds if you get too many or too few notes
- Higher quality audio files produce more accurate results

## How to Use

1. **Add the Audio to MIDI block** to your OOMOL workflow
2. **Select your audio file** using the file picker
3. **Adjust settings** if needed (defaults work well for most cases)
4. **Run the workflow** and get your MIDI file
5. **Open the MIDI file** in any music software (GarageBand, FL Studio, MuseScore, etc.)

## Project Structure

```
audio-to-midi/
├── flows/              # Example workflows
├── tasks/              # Reusable blocks
│   └── audio_to_midi/  # Audio to MIDI conversion block
├── README.md           # This file
└── package files       # Dependencies and configuration
```

## Technology

This project uses **Spotify's Basic Pitch** model, a state-of-the-art AI trained to detect musical notes in audio recordings. It can handle polyphonic music (multiple notes playing simultaneously), making it suitable for complex musical passages.

## Requirements

- OOMOL Platform (version 0.0.1 or higher)
- Audio files in supported formats (MP3, WAV, FLAC, OGG, M4A)
- Python environment (automatically handled by OOMOL)

## Limitations

- Works best with single instrument recordings
- Full band mixes may produce less accurate results
- Very quiet or heavily distorted audio may not transcribe well
- Drum tracks are not suitable for MIDI conversion

## Support

For issues or questions:
- Check the OOMOL documentation
- Review the block settings and adjust thresholds
- Try with different audio files to understand the tool's capabilities

## License

This project uses open-source components:
- Basic Pitch by Spotify (Apache 2.0 License)
- TensorFlow for machine learning inference

---

**Made for OOMOL Platform** - Visual workflow automation for creative tasks
