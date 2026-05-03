import gradio as gr


def qwen3_tts_ui():
    gr.Markdown(
        """
    # Qwen3 tts
    
    This is a template extension. Replace this content with your extension's functionality.
    
    To use it, simply modify this UI and add your custom logic.
    """
    )
    
    # Add your UI components here
    # Example:
    # with gr.Row():
    #     with gr.Column():
    #         input_text = gr.Textbox(label="Input")
    #         button = gr.Button("Process")
    #     with gr.Column():
    #         output_text = gr.Textbox(label="Output")
    # 
    # button.click(
    #     fn=your_processing_function,
    #     inputs=[input_text],
    #     outputs=[output_text],
    #     api_name="qwen3_tts",
    # )


def extension__tts_generation_webui():
    qwen3_tts_ui()
    
    return {
        "package_name": "tts_webui_extension.qwen3_tts",
        "name": "Qwen3 tts",
        "requirements": "git+https://github.com/rsxdalv/tts_webui_extension.qwen3_tts@main",
        "description": "A template extension for TTS Generation WebUI",
        "extension_type": "interface",
        "extension_class": "text-to-speech",
        "author": "Your Name",
        "extension_author": "rsxdalv",
        "license": "MIT",
        "website": "https://github.com/rsxdalv/tts_webui_extension.qwen3_tts",
        "extension_website": "https://github.com/rsxdalv/tts_webui_extension.qwen3_tts",
        "extension_platform_version": "0.0.1",
    }


if __name__ == "__main__":
    if "demo" in locals():
        locals()["demo"].close()
    with gr.Blocks() as demo:
        with gr.Tab("Qwen3 tts", id="qwen3_tts"):
            qwen3_tts_ui()

    demo.launch(
        server_port=7772,  # Change this port if needed
    )
