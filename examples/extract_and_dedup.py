import sys

from kinoryx_frames import build_manifest, deduplicate_frames, extract_frames

frames = extract_frames(sys.argv[1], "./frames")
unique = deduplicate_frames(frames)
build_manifest(unique, "frames.json")
print(f"Kept {len(unique)} of {len(frames)} frames")
