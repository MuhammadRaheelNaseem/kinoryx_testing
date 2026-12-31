import pytest
from PIL import Image

from kinoryx_frames import deduplicate_frames, limit_frames


def make(tmp_path, colours):
    paths = []
    for i, colour in enumerate(colours, 1):
        path = tmp_path / f"frame_{i:06d}.jpg"
        Image.new("RGB", (160, 90), colour).save(path)
        paths.append(path)
    return paths


def test_drops_consecutive_duplicate(tmp_path):
    p = make(tmp_path, ["black", "black", "white"])
    assert deduplicate_frames(p) == [p[0], p[2]]


def test_window_removes_alternating_frames(tmp_path):
    p = make(tmp_path, ["black", "white", "black", "white"])
    assert deduplicate_frames(p, window=1) == p
    assert deduplicate_frames(p, window=2) == p[:2]


def test_empty_input():
    assert deduplicate_frames([]) == []


def test_bad_window():
    with pytest.raises(ValueError):
        deduplicate_frames([], window=0)


def test_limit_is_evenly_spread():
    assert limit_frames(list(range(10)), 5) == [0, 2, 4, 6, 8]
    assert limit_frames([1, 2], None) == [1, 2]
    with pytest.raises(ValueError):
        limit_frames([1], 0)
