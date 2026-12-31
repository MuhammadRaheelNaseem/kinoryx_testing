import json
import shutil
import subprocess

import pytest

from kinoryx_frames import process_video
from kinoryx_frames.cli import main


@pytest.mark.skipif(shutil.which("ffmpeg") is None, reason="ffmpeg not installed")
def test_end_to_end(tmp_path):
    video = tmp_path / "clip.mp4"
    subprocess.run(
        ["ffmpeg", "-loglevel", "error", "-f", "lavfi", "-i", "color=black:s=160x90:d=3",
         "-f", "lavfi", "-i", "color=white:s=160x90:d=3",
         "-filter_complex", "concat=n=2", str(video)],
        check=True,
    )
    manifest = tmp_path / "out.json"
    result = process_video(str(video), str(tmp_path / "f"), manifest_path=str(manifest))
    assert result.extracted == 6
    assert [f["time"] for f in json.loads(manifest.read_text())["frames"]] == [0.0, 3.0]


def test_missing_video_returns_error(tmp_path, capsys):
    assert main([str(tmp_path / "none.mp4")]) == 1
    assert "video not found" in capsys.readouterr().err
