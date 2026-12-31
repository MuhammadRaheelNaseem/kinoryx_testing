from pathlib import Path

from PIL import Image, ImageChops, ImageStat

THUMB_SIZE = (160, 90)


def _thumb(path: Path) -> Image.Image:
    with Image.open(path) as image:
        return image.convert("RGB").resize(THUMB_SIZE)


def _diff(a: Image.Image, b: Image.Image) -> float:
    return sum(ImageStat.Stat(ImageChops.difference(a, b)).mean) / 3


def difference(a: Path, b: Path) -> float:
    """Mean absolute RGB difference, from 0 (identical) to 255."""
    return _diff(_thumb(a), _thumb(b))


def is_similar(a: Path, b: Path, threshold: float = 2.5) -> bool:
    return difference(a, b) < threshold


def deduplicate_frames(
    frames: list[Path], threshold: float = 2.5, window: int = 1
) -> list[Path]:
    """Drop frames similar to any of the last `window` kept frames.

    A window above 1 also removes repeats such as A, B, A, B camera cuts.
    """
    if window < 1:
        raise ValueError("window must be at least 1")
    kept: list[Path] = []
    recent: list[Image.Image] = []
    for frame in frames:
        thumb = _thumb(frame)
        if any(_diff(thumb, other) < threshold for other in recent):
            continue
        kept.append(frame)
        recent = (recent + [thumb])[-window:]
    return kept
