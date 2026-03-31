import pathlib

import gradio as gr
import requests


def recognize(file: str) -> tuple[dict, ...]:
    """Reacts to gr.File changes"""
    if file is None:
        return [gr.update(visible=False)] * 6

    path_to_img = pathlib.Path(file)
    with open(path_to_img, 'rb') as f:
        try:
            html_result = requests.post(
                'http://api:9999/recognize',
                files={'upl_file': f},
            ).json()
        except Exception:
            html_result = 'The API service has not been launched yet.'

    # html_result = html_result.split('<body>')[1].split('</body>')[0].strip()
    html_result = html_result.strip()
    return (
        gr.update(visible=True),
        gr.update(value=file, visible=True),
        gr.update(visible=True),
        gr.update(value=html_result, visible=True),
        gr.update(visible=True),
        gr.update(value=html_result, visible=True),
    )


with gr.Blocks() as demo:
    with gr.Column(elem_classes="centered-col"):
        gr.Markdown('# Table Recognition')
        gr.Markdown(
            'Recognition of tables based on their images. '
            'Image processing can take up to several minutes.'
        )
        file_input = gr.File(
            label='Upload Image',
            type='filepath',
        )
        your_image = gr.Markdown(value='Your image:', visible=False)
        image_output = gr.Image(visible=False)
        result_label = gr.Markdown(value='Recognition Result:', visible=False)
        html_output = gr.Markdown(visible=False, sanitize_html=False)
        html_label = gr.Markdown(value='HTML code:', visible=False)
        text_output = gr.Code(visible=False, language='html')

    file_input.change(
        fn=recognize,
        inputs=file_input,
        outputs=[
            your_image,
            image_output,
            result_label,
            html_output,
            html_label,
            text_output,
        ]
    )

css = """
.centered-col {
    max-width: 800px;
    margin: 0 auto;
    width: 100%;
}

h1 {
    text-align: center;
}
"""

demo.launch(
    server_name='0.0.0.0',
    css=css,
)
