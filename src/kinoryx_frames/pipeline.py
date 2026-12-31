from dataclasses import dataclass
from pathlib import Path

from .dedup import deduplicate_frames
from .extractor import extract_frames
from .manifest import build_manifest


@dataclass(frozen=True)
class Result:
    extracted: int
    kept: list[Path]
    manifest: dict


def limit_frames(frames: list[Path], max_frames: int | None) -> list[Path]:
    """Pick at most `max_frames` frames, evenly spread across the list."""
    if max_frames is None:
        return list(frames)
    if max_frames < 1:
        raise ValueError("max_frames must be at least 1")
    if len(frames) <= max_frames:
        return list(frames)
    step = len(frames) / max_frames
    return [frames[int(i * step)] for i in range(max_frames)]


def process_video(
    video_path: str,
    output_dir: str = "frames",
    fps: float = 1.0,
    threshold: float = 2.5,
    window: int = 1,
    max_frames: int | None = None,
    manifest_path: str = "frames.json",
) -> Result:
    """Extract, deduplicate, limit and write the manifest."""
    frames = extract_frames(video_path, output_dir, fps)
    kept = limit_frames(deduplicate_frames(frames, threshold, window), max_frames)
    return Result(len(frames), kept, build_manifest(kept, manifest_path, fps))
