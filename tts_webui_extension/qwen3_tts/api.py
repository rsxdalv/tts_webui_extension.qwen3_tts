from tts_webui.utils.manage_model_state import manage_model_state

MODEL_NAME = "Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice"


def get_device():
    import torch

    if torch.cuda.is_available():
        return "cuda"
    elif torch.backends.mps.is_available():
        return "mps"
    else:
        return "cpu"


@manage_model_state("qwen3_tts")
def get_model(repo: str = MODEL_NAME):
    from qwen_tts import Qwen3TTSModel

    device = get_device()
    model = Qwen3TTSModel.from_pretrained(repo)
    model.to(device)
    return model


def tts(model_name: str, text: str, voice: str = None, speed: float = 1.0, **kwargs):
    """
    Generate TTS audio using Qwen3-TTS CustomVoice model.

    Args:
        model_name: The model identifier (e.g., "Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice")
        text: The text to synthesize
        voice: Speaker name (for CustomVoice models)
        speed: Speech speed multiplier
        **kwargs: Additional generation parameters

    Returns:
        Tuple of (audio_data, sample_rate)
    """
    m = get_model(model_name)

    # Default speaker if not provided
    if voice is None:
        speakers = m.get_supported_speakers()
        if speakers:
            voice = speakers[0]
        else:
            voice = "neutral"

    # Get language from kwargs or default to auto
    language = kwargs.pop("language", "Auto")

    # Generate speech
    wavs, sr = m.generate_custom_voice(
        text=text,
        speaker=voice,
        language=language,
        **kwargs,
    )

    # Return first audio result with sample rate
    audio = wavs[0] if isinstance(wavs, list) else wavs
    return (sr, audio)
