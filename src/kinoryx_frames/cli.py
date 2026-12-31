import argparse
import sys

from .extractor import ExtractionError
from .pipeline import process_video


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="kinoryx-frames", description="Extract and deduplicate video frames."
    )
    p.add_argument("video", help="input video file")
    p.add_argument("--out", default="frames", help="frame directory (default: %(default)s)")
    p.add_argument("--fps", type=float, default=1.0, help="frames sampled per second")
    p.add_argument("--threshold", type=float, default=2.5, help="higher removes more")
    p.add_argument("--window", type=int, default=1, help="kept frames to compare against")
    p.add_argument("--max-frames", type=int, help="upper limit on kept frames")
    p.add_argument("--manifest", default="frames.json", help="output JSON file")
    return p


def main(argv: list[str] | None = None) -> int:
    a = build_parser().parse_args(argv)
    try:
        result = process_video(
            a.video, a.out, a.fps, a.threshold, a.window, a.max_frames, a.manifest
        )
    except (ExtractionError, ValueError, OSError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 1
    print(f"Extracted {result.extracted} frames, kept {len(result.kept)}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
