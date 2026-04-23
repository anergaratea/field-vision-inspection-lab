# Field Vision Inspection Lab

`Field Vision Inspection Lab` is a portfolio-oriented computer vision project for field inspection workflows.

It simulates a practical scenario common in utilities, infrastructure and industrial operations: reviewing field imagery to detect visible assets, warning elements and inspection issues, then summarizing operational KPIs.

## Why this project is interesting

This repo is inspired by current open-source computer vision trends visible on Hugging Face and GitHub around:

- promptable segmentation demos such as SAM-style workflows
- open detection models like RT-DETR and DETR
- rich visual exploration spaces such as TIPSv2

Instead of cloning a foundation-model demo, this project packages the idea into a recruiter-friendly operational workflow:

- generate or inspect field scenes
- detect relevant visual elements
- score inspection quality
- aggregate batch KPIs for operations teams

## What the app does

- Renders synthetic field-inspection scenes
- Detects warning signs, utility poles and risk hotspots
- Produces scene-level summaries
- Computes batch KPIs such as:
  - asset_detection_rate
  - sign_visibility_rate
  - hotspot_rate
  - average_scene_risk

## Why it fits an AI portfolio

This project shows:

- computer vision thinking applied to operations
- KPI-driven monitoring
- explainable heuristics as a baseline before heavier models
- a clean path toward real model integration

## Repository structure

```text
field-vision-inspection-lab/
├── app.py
├── requirements.txt
├── src/
│   └── field_vision_inspection_lab/
└── tests/
```

## Quickstart

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

## Future upgrades

- Replace rule-based detectors with RT-DETR or Florence-style grounding
- Add SAM-style segmentation overlays
- Connect to drone or mobile inspection image pipelines
- Export detections and KPIs to a database or dashboard

## References that inspired the direction

- [google/TIPSv2](https://hf.co/spaces/google/TIPSv2)
- [SAM2 Image Predictor](https://hf.co/spaces/fffiloni/SAM2-Image-Predictor)
- [PekingU/rtdetr_r18vd_coco_o365](https://hf.co/PekingU/rtdetr_r18vd_coco_o365)
- [facebook/detr-resnet-50](https://hf.co/facebook/detr-resnet-50)

## License

MIT
