import gradio as gr

from .api import get_model


def qwen3_tts_ui():
    gr.Markdown("# Qwen3 TTS")

    MODEL_NAME = "Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice"

    with gr.Row():
        with gr.Column():
            input_text = gr.Textbox(label="Input Text", lines=5, placeholder="Enter text to synthesize...")
            voice = gr.Dropdown(label="Speaker", choices=[], value=None)
            language = gr.Dropdown(
                label="Language",
                choices=["Auto", "en", "zh", "ja", "ko", "de", "fr", "ru", "pt", "es", "it"],
                value="Auto",
            )
            speed = gr.Slider(label="Speed", minimum=0.5, maximum=2.0, value=1.0, step=0.1)
            generate_btn = gr.Button("Generate", variant="primary")

        with gr.Column():
            output_audio = gr.Audio(label="Generated Audio", type="numpy")

    # Load available voices
    def load_voices():
        try:
            m = get_model(MODEL_NAME)
            speakers = m.get_supported_speakers()
            if speakers:
                return gr.update(choices=speakers, value=speakers[0] if speakers else None)
        except Exception:
            pass
        return gr.update(choices=["neutral"], value="neutral")

    voice.change(fn=load_voices, inputs=[], outputs=[voice])

    generate_btn.click(
        fn=tts_wrapper,
        inputs=[input_text, voice, language, speed],
        outputs=[output_audio],
        api_name="qwen3_tts",
    )


def tts_wrapper(text: str, voice: str, language: str, speed: float):
    from .api import tts as api_tts

    if not text:
        return None

    result = api_tts(
        model_name="Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice",
        text=text,
        voice=voice,
        speed=speed,
        language=language,
    )

    sr, audio = result
    return (sr, audio)


def extension__tts_generation_webui():
    qwen3_tts_ui()
    from .openai_api_adapter import register

    register()

    return {
        "package_name": "tts_webui_extension.qwen3_tts",
        "name": "Qwen3 TTS (uv)",
        "requirements": "git+https://github.com/rsxdalv/tts_webui_extension.qwen3_tts@main",
        "description": "Qwen3-TTS speech synthesis extension for TTS Generation WebUI",
        "extension_type": "interface",
        "extension_class": "text-to-speech",
        "author": "rsxdalv",
        "extension_author": "rsxdalv",
        "license": "Apache-2.0",
        "website": "https://github.com/rsxdalv/tts_webui_extension.qwen3_tts",
        "extension_website": "https://github.com/rsxdalv/tts_webui_extension.qwen3_tts",
        "extension_platform_version": "0.0.1",
        "proxy": "native",
    }


if __name__ == "__main__":
    if "demo" in locals():
        locals()["demo"].close()
    with gr.Blocks() as demo:
        with gr.Tab("Qwen3 TTS", id="qwen3_tts"):
            qwen3_tts_ui()

    demo.launch(server_port=7772)
