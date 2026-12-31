# How it works

1. FFmpeg samples the video at `--fps`.
2. Each frame is resized to a 160x90 RGB thumbnail.
3. The mean absolute difference to recent kept frames is computed.
4. A frame below `--threshold` is skipped.
5. `--max-frames` thins the result evenly.
6. Timestamps are derived from the frame number and `fps`, so they are approximate.

## Limitations
- A small change in a large static scene (for example, a line of text) can be missed.
  Lower the threshold for screen recordings.
- Camera shake makes frames look different. Raise the threshold.
- Events shorter than the sampling interval can be skipped.
