from pathlib import Path
import sys

import gradio as gr
import pandas as pd

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from field_vision_inspection_lab.pipeline import batch_inspection_report, inspect_named_scene, list_scene_names


def inspect_scene(scene_name: str):
    image, detections, summary = inspect_named_scene(scene_name)
    return image, pd.DataFrame(detections), pd.DataFrame([summary])


def run_batch():
    report, kpis = batch_inspection_report()
    return pd.DataFrame(report), pd.DataFrame(kpis)


with gr.Blocks(title="Field Vision Inspection Lab") as demo:
    gr.Markdown(
        """
        # Field Vision Inspection Lab
        Simulate field-inspection computer vision workflows and operational KPIs.
        """
    )

    with gr.Tab("Scene Inspector"):
        scene_name = gr.Dropdown(choices=list_scene_names(), value=list_scene_names()[0], label="Synthetic scene")
        inspect_button = gr.Button("Inspect Scene", variant="primary")
        image_output = gr.Image(label="Rendered scene", type="pil")
        detections_output = gr.Dataframe(label="Detections")
        summary_output = gr.Dataframe(label="Scene summary")
        inspect_button.click(inspect_scene, inputs=[scene_name], outputs=[image_output, detections_output, summary_output])

    with gr.Tab("Batch KPIs"):
        batch_button = gr.Button("Run Batch Inspection", variant="primary")
        batch_report = gr.Dataframe(label="Scene report")
        batch_kpis = gr.Dataframe(label="Batch KPIs")
        batch_button.click(run_batch, outputs=[batch_report, batch_kpis])


if __name__ == "__main__":
    demo.launch()
