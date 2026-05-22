import os


def register():
    try:
        if os.environ.get("OPENAI_PROXY_HOST"):
            register_unsafe_outprocess()
        else:
            register_unsafe_inprocess()
    except Exception as e:
        print(f"Error registering API adapter: {e}")


def register_unsafe_inprocess():
    from tts_webui_extension.openai_tts_api.services.tts_adapter_registry import register_tts_adapter

    register_tts_adapter("qwen3_tts", _make_tts_fn())


def register_unsafe_outprocess():
    from tts_webui_extension.openai_tts_api.harness import setup_oai_server

    setup_oai_server(tts_fn=_make_tts_fn(), get_voices_fn=_get_voices_fn, model="qwen3_tts")


def _make_tts_fn():
    def tts_fn(
        model: str, text: str, voice: str | None, speed: float | None, params: dict
    ) -> dict:
        from .api import tts as api_tts

        model_name = params.get("model_name", "Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice")
        return api_tts(
            model_name=model_name, text=text, voice=voice, speed=speed or 1.0
        )

    return tts_fn


def _get_voices_fn(model: str):
    try:
        from .api import get_model

        m = get_model("Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice")
        speakers = m.get_supported_speakers()
        if speakers:
            return speakers
    except Exception:
        pass
    return ["neutral"]