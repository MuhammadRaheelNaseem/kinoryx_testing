import shutil
import subprocess
from pathlib import Path


class ExtractionError(RuntimeError):
    """Raised when frames cannot be extracted."""


def extract_frames(video_path: str, output_dir: str, fps: float = 1.0) -> list[Path]:
    """Extract frames at `fps` frames per second.

    Existing frame_*.jpg files in `output_dir` are deleted first.
    """
    if fps <= 0:
        raise ValueError("fps must be greater than 0")
    if not Path(video_path).is_file():
        raise ExtractionError(f"video not found: {video_path}")
    if shutil.which("ffmpeg") is None:
        raise ExtractionError("ffmpeg is not installed or not on PATH")

    out = Path(output_dir)
    out.mkdir(parents=True, exist_ok=True)
    for old in out.glob("frame_*.jpg"):
        old.unlink()

    run = subprocess.run(
        ["ffmpeg", "-nostdin", "-loglevel", "error", "-i", str(video_path),
         "-vf", f"fps={fps}", "-q:v", "2", str(out / "frame_%06d.jpg")],
        capture_output=True,
        check=False,
        text=True,
        errors="replace",
    )
    if run.returncode != 0:
        raise ExtractionError(run.stderr.strip() or "ffmpeg failed")
    return sorted(out.glob("frame_*.jpg"))
