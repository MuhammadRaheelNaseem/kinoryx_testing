# kinoryx-frames

Videos contain many near-identical frames. Sending all of them to a vision-language model
wastes tokens and time. `kinoryx-frames` samples a video with FFmpeg, removes near-duplicates
and writes a timestamped JSON manifest.

## Requirements
- Python 3.10+
- `ffmpeg` on `PATH` (Windows: `winget install ffmpeg`; macOS: `brew install ffmpeg`;
  Ubuntu: `sudo apt install ffmpeg`)

## Install
```bash
git clone https://github.com/MuhammadRaheelNaseem/kinoryx_testing.git
cd kinoryx_testing
pip install -e .
```

## Quick start
```bash
kinoryx-frames input.mp4
```

| Option | Default | Meaning |
|---|---|---|
| `--out` | `frames` | Frame folder. Old `frame_*.jpg` files in it are deleted. |
| `--fps` | `1.0` | Frames sampled per second |
| `--threshold` | `2.5` | Difference (0-255) below which frames count as duplicates |
| `--window` | `1` | Number of recent kept frames to compare against |
| `--max-frames` | none | Limit the kept frames, evenly spread |
| `--manifest` | `frames.json` | Output file |

Dropped frames stay in the frame folder; the manifest lists only the kept ones.

## Python
```python
from kinoryx_frames import process_video

result = process_video("input.mp4", max_frames=40, window=3)
print(result.extracted, len(result.kept))
```

## Docs
- [How it works](docs/how-it-works.md)
- [Roadmap](docs/roadmap.md)
- [Contributing](CONTRIBUTING.md)

## License
MIT
