"""Validate an edit timeline and explicit handoffs, not rendered video."""
import argparse
import json
import sys
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def word(value):
    return isinstance(value, str) and bool(value.strip())


def window(row, limit, where):
    require(isinstance(row, dict), f"{where}: object required")
    a, b = row.get("start_ms"), row.get("end_ms")
    require(type(a) is int and type(b) is int and 0 <= a < b <= limit,
            f"{where}: invalid millisecond window ({a}, {b})")
    return a, b


def check(board):
    require(isinstance(board, dict), "board: object required")
    limit, shots, audio = (board.get(k) for k in ("target_ms", "shots", "audio"))
    require(type(limit) is int and limit > 0, "target_ms: positive integer required")
    require(isinstance(shots, list) and shots, "shots: nonempty list required")
    require(isinstance(audio, list), "audio: list required")
    cursor, previous, ids = 0, None, set()
    for i, shot in enumerate(shots, 1):
        a, b = window(shot, limit, f"shot {i}")
        name = shot.get("id")
        require(word(name) and name not in ids, f"shot {i}: missing or duplicate id")
        ids.add(name)
        require(a == cursor, f"{name}: start {a}, expected {cursor}")
        before, after = shot.get("in"), shot.get("out")
        for state in (before, after):
            require(isinstance(state, dict) and state and
                    all(word(k) and word(v) for k, v in state.items()),
                    f"{name}: nonempty state map of strings required")
        require(before.keys() == after.keys(), f"{name}: state keys changed")
        if previous is not None:
            for k in sorted(previous.keys() | before.keys()):
                require(previous.get(k) == before.get(k),
                        f"{name}: cut mismatch {k}: {previous.get(k)!r} -> {before.get(k)!r}")
        if before != after:
            require(word(shot.get("change")), f"{name}: explain state change")
        previous, cursor = after, b
    require(cursor == limit, f"timeline ends at {cursor}, expected {limit}")
    tracks = {}
    for i, cue in enumerate(audio, 1):
        a, b = window(cue, limit, f"cue {i}")
        track = cue.get("track")
        require(word(track) and word(cue.get("text")), f"cue {i}: track and text required")
        tracks.setdefault(track, []).append((a, b))
    for track, cues in tracks.items():
        cues.sort()
        for first, second in zip(cues, cues[1:]):
            require(first[1] <= second[0], f"{track}: overlapping cues")
    return f"OK | {len(shots)} shots | {limit} ms | {len(audio)} cues"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("board", type=Path)
    args = parser.parse_args()
    try:
        print(check(json.loads(args.board.read_text(encoding="utf-8"))))
    except (OSError, ValueError) as problem:
        print(f"ERROR: {problem}", file=sys.stderr)
        sys.exit(1)
