from __future__ import annotations

from dataclasses import dataclass

import numpy as np
from PIL import Image, ImageDraw


@dataclass
class SceneSpec:
    name: str
    sign_positions: list[tuple[int, int, int, int]]
    pole_positions: list[tuple[int, int, int, int]]
    hotspot_positions: list[tuple[int, int, int, int]]


SCENES = [
    SceneSpec(
        name="clear_inspection_route",
        sign_positions=[(40, 60, 120, 140)],
        pole_positions=[(220, 40, 250, 240)],
        hotspot_positions=[],
    ),
    SceneSpec(
        name="vegetation_risk_zone",
        sign_positions=[(55, 80, 135, 160)],
        pole_positions=[(240, 35, 270, 240)],
        hotspot_positions=[(310, 160, 360, 210)],
    ),
    SceneSpec(
        name="low_visibility_warning_area",
        sign_positions=[(30, 120, 90, 180)],
        pole_positions=[(220, 50, 255, 235)],
        hotspot_positions=[(330, 170, 390, 230)],
    ),
]


def list_scene_names() -> list[str]:
    return [scene.name for scene in SCENES]


def get_scene(scene_name: str) -> SceneSpec:
    return next(scene for scene in SCENES if scene.name == scene_name)


def render_scene(scene: SceneSpec) -> Image.Image:
    image = Image.new("RGB", (420, 260), color=(211, 233, 201))
    draw = ImageDraw.Draw(image)
    draw.rectangle((0, 190, 420, 260), fill=(140, 120, 95))

    for box in scene.pole_positions:
        draw.rectangle(box, fill=(110, 90, 70))
    for box in scene.sign_positions:
        draw.rectangle(box, fill=(240, 210, 40))
        draw.line((box[0] + 10, box[1] + 10, box[2] - 10, box[3] - 10), fill=(30, 30, 30), width=4)
        draw.line((box[2] - 10, box[1] + 10, box[0] + 10, box[3] - 10), fill=(30, 30, 30), width=4)
    for box in scene.hotspot_positions:
        draw.ellipse(box, fill=(220, 70, 50))

    return image


def find_colored_regions(image_array: np.ndarray, lower: tuple[int, int, int], upper: tuple[int, int, int]) -> list[tuple[int, int, int, int]]:
    mask = np.all((image_array >= np.array(lower)) & (image_array <= np.array(upper)), axis=2)
    coords = np.argwhere(mask)
    if coords.size == 0:
        return []
    y_min, x_min = coords.min(axis=0)
    y_max, x_max = coords.max(axis=0)
    return [(int(x_min), int(y_min), int(x_max), int(y_max))]


def inspect_image(image: Image.Image) -> list[dict]:
    image_array = np.array(image)
    detections = []
    for label, lower, upper, risk_weight in [
        ("warning_sign", (220, 180, 0), (255, 235, 90), 0.1),
        ("utility_pole", (80, 60, 45), (135, 110, 90), 0.2),
        ("risk_hotspot", (180, 40, 30), (255, 100, 90), 0.7),
    ]:
        for box in find_colored_regions(image_array, lower, upper):
            detections.append(
                {
                    "label": label,
                    "x1": box[0],
                    "y1": box[1],
                    "x2": box[2],
                    "y2": box[3],
                    "risk_weight": risk_weight,
                }
            )
    return detections


def summarize_detections(scene_name: str, detections: list[dict]) -> dict:
    labels = [item["label"] for item in detections]
    hotspot_count = labels.count("risk_hotspot")
    sign_count = labels.count("warning_sign")
    pole_count = labels.count("utility_pole")
    average_risk = round(sum(item["risk_weight"] for item in detections) / max(len(detections), 1), 4)
    return {
        "scene_name": scene_name,
        "warning_signs": sign_count,
        "utility_poles": pole_count,
        "risk_hotspots": hotspot_count,
        "scene_risk": round(average_risk + hotspot_count * 0.2, 4),
        "inspection_status": "needs_attention" if hotspot_count else "ok",
    }


def inspect_named_scene(scene_name: str):
    scene = get_scene(scene_name)
    image = render_scene(scene)
    detections = inspect_image(image)
    summary = summarize_detections(scene_name, detections)
    return image, detections, summary


def batch_inspection_report() -> tuple[list[dict], list[dict]]:
    report = []
    for scene_name in list_scene_names():
        _, detections, summary = inspect_named_scene(scene_name)
        summary["detections"] = len(detections)
        report.append(summary)

    total_scenes = len(report)
    sign_visibility_rate = round(sum(1 for row in report if row["warning_signs"] > 0) / total_scenes, 4)
    hotspot_rate = round(sum(1 for row in report if row["risk_hotspots"] > 0) / total_scenes, 4)
    asset_detection_rate = round(sum(1 for row in report if row["utility_poles"] > 0) / total_scenes, 4)
    average_scene_risk = round(sum(row["scene_risk"] for row in report) / total_scenes, 4)

    kpis = [
        {"metric": "scenes_processed", "value": total_scenes},
        {"metric": "asset_detection_rate", "value": asset_detection_rate},
        {"metric": "sign_visibility_rate", "value": sign_visibility_rate},
        {"metric": "hotspot_rate", "value": hotspot_rate},
        {"metric": "average_scene_risk", "value": average_scene_risk},
    ]
    return report, kpis
