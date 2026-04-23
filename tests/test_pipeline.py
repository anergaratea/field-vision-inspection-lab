from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from field_vision_inspection_lab.pipeline import inspect_named_scene


def test_scene_contains_detected_pole():
    _, detections, summary = inspect_named_scene("clear_inspection_route")
    assert any(item["label"] == "utility_pole" for item in detections)
    assert summary["utility_poles"] >= 1
