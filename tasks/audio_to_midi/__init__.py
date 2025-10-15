#region generated meta
import typing
class Inputs(typing.TypedDict):
    audio_file: str
    onset_threshold: float | None
    frame_threshold: float | None
    minimum_note_length: float | None
    minimum_frequency: float | None
    maximum_frequency: float | None
class Outputs(typing.TypedDict):
    midi_file: typing.NotRequired[str]
    note_count: typing.NotRequired[int]
#endregion

from oocana import Context
import os
from pathlib import Path

def main(params: Inputs, context: Context) -> Outputs:
    """
    Convert audio file to MIDI using Spotify's Basic Pitch model.

    Args:
        params: Input parameters containing audio file path and conversion settings
        context: OOMOL context object

    Returns:
        Dictionary containing MIDI file path and note count
    """
    # Import here to avoid module-level initialization issues
    from basic_pitch.inference import predict

    # Get input parameters
    audio_file = params["audio_file"]
    onset_threshold = params.get("onset_threshold", 0.5)
    frame_threshold = params.get("frame_threshold", 0.3)
    minimum_note_length = params.get("minimum_note_length", 0.127)
    minimum_frequency = params.get("minimum_frequency")
    maximum_frequency = params.get("maximum_frequency")

    # Validate audio file exists
    if not os.path.exists(audio_file):
        raise ValueError(f"Audio file not found: {audio_file}")

    # Validate audio file extension
    valid_extensions = ['.mp3', '.wav', '.flac', '.ogg', '.m4a']
    file_ext = Path(audio_file).suffix.lower()
    if file_ext not in valid_extensions:
        raise ValueError(f"Unsupported audio format: {file_ext}. Supported formats: {', '.join(valid_extensions)}")

    # Create output directory
    output_dir = "/oomol-driver/oomol-storage"
    os.makedirs(output_dir, exist_ok=True)

    # Generate output filename
    audio_filename = Path(audio_file).stem
    midi_output_path = os.path.join(output_dir, f"{audio_filename}.mid")

    # Use default model (no need to call build_icassp_2022_model_path)
    # The predict function will use the default model automatically

    # Run Basic Pitch inference with default model
    model_output, midi_data, note_events = predict(
        audio_path=audio_file,
        onset_threshold=onset_threshold,
        frame_threshold=frame_threshold,
        minimum_note_length=minimum_note_length,
        minimum_frequency=minimum_frequency,
        maximum_frequency=maximum_frequency,
        melodia_trick=True
    )

    # Save MIDI file
    midi_data.write(midi_output_path)

    # Count total notes
    note_count = len(note_events)

    return {
        "midi_file": midi_output_path,
        "note_count": note_count
    }
