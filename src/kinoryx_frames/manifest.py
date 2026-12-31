import json
from pathlib import Path


def build_manifest(frames: list[Path], output_file: str = "frames.json", fps: float = 1.0) -> dict:
    """Write kept frames with approximate timestamps (seconds)."""
    items = []
    for path in frames:
        number = int(path.stem.split("_")[-1])
        items.append({"time": round((number - 1) / fps, 3), "path": str(path)})
    data = {"count": len(items), "frames": items}
    Path(output_file).write_text(json.dumps(data, indent=2), encoding="utf-8")
    return data
