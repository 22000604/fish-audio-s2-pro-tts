import gradio as gr

from src.fish_service import FishAudioService


# ---------------------------------------------------------
# Configuration
# ---------------------------------------------------------

MODEL_NAME = "s2.1-pro-free"
LANGUAGE_NAME = "Arabic"
LANGUAGE_CODE = "ar"


# ---------------------------------------------------------
# Initialize Fish Audio service
# ---------------------------------------------------------

print("Initializing Fish Audio S2.1 Pro Free...")

fish_service = FishAudioService()


# ---------------------------------------------------------
# TTS generation
# ---------------------------------------------------------

def generate_speech(text, reference_audio=None):
    """
    Generate Arabic speech using Fish Audio S2.1 Pro Free.

    Reference audio is currently displayed in the UI but is not
    sent directly to the API yet. Voice cloning will be connected
    through a Fish Audio reference_id.
    """

    try:
        if not text or not text.strip():
            raise gr.Error("Please enter some Arabic text.")

        # Voice cloning will later use a Fish Audio reference_id.
        # For now, keep this None so normal TTS works.
        reference_id = None

        result = fish_service.generate(
            text=text,
            reference_id=reference_id,
        )

        reference_status = (
            "Uploaded - not connected to API yet"
            if reference_audio
            else "Not used"
        )

        info = f"""
### Generation Information

**Model:** Fish Audio S2.1 Pro Free

**Language:** {LANGUAGE_NAME} (`{LANGUAGE_CODE}`)

**Backend:** Fish Audio API

**Reference Audio:** {reference_status}

**Generation time:** {result["generation_time"]:.2f} s

**Output file:** `{result["output_filename"]}`

**Model ID:** `{result["model"]}`
"""

        return (
            result["audio_path"],
            result["audio_path"],
            info,
        )

    except gr.Error:
        raise

    except Exception as exc:
        raise gr.Error(
            f"Generation failed: {exc}"
        ) from exc


# ---------------------------------------------------------
# User Interface
# ---------------------------------------------------------

with gr.Blocks(
    title="Fish Audio S2.1 Pro - Arabic TTS"
) as app:

    gr.Markdown(
        """
# Fish Audio S2.1 Pro — Arabic TTS

Arabic text-to-speech application using the
**Fish Audio S2.1 Pro Free API**.

This interface is designed for the standardized Arabic
evaluation tests in the TTS assignment.
"""
    )

    with gr.Row():

        # -------------------------------------------------
        # Input column
        # -------------------------------------------------

        with gr.Column(scale=2):

            text_input = gr.Textbox(
                label="Arabic Text",
                placeholder="اكتب النص العربي هنا...",
                lines=10,
            )

            character_count = gr.Markdown(
                "Characters: 0"
            )

            reference_audio = gr.Audio(
                label="Reference Audio (Optional)",
                type="filepath",
            )

            gr.Markdown(
                """
**Reference Audio**

The reference audio is displayed here for the voice-cloning
test. Fish Audio API voice cloning will be connected using a
`reference_id` in the next step.
"""
            )

            generate_button = gr.Button(
                "Generate Speech",
                variant="primary",
            )

        # -------------------------------------------------
        # Output column
        # -------------------------------------------------

        with gr.Column(scale=1):

            audio_output = gr.Audio(
                label="Generated Audio",
                type="filepath",
            )

            download_output = gr.File(
                label="Download Audio",
            )

            generation_info = gr.Markdown(
                "Generation information will appear here."
            )

    # -----------------------------------------------------
    # Character counter
    # -----------------------------------------------------

    def update_character_count(text):
        return f"Characters: {len(text or '')}"

    text_input.change(
        fn=update_character_count,
        inputs=text_input,
        outputs=character_count,
    )

    # -----------------------------------------------------
    # Generate button
    # -----------------------------------------------------

    generate_button.click(
        fn=generate_speech,
        inputs=[
            text_input,
            reference_audio,
        ],
        outputs=[
            audio_output,
            download_output,
            generation_info,
        ],
    )


# ---------------------------------------------------------
# Launch
# ---------------------------------------------------------

if __name__ == "__main__":
    app.launch()