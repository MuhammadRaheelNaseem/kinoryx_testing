"""Extract video frames and remove near-duplicates."""

from .dedup import deduplicate_frames, difference, is_similar
from .extractor import ExtractionError, extract_frames
from .manifest import build_manifest
from .pipeline import Result, limit_frames, process_video

__version__ = "0.2.0"
__all__ = [
    "ExtractionError",
    "Result",
    "build_manifest",
    "deduplicate_frames",
    "difference",
    "extract_frames",
    "is_similar",
    "limit_frames",
    "process_video",
]
