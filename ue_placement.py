"""Unreal Editor Python. X forward, Y right, measurements in centimeters."""
import math
from pathlib import Path
import sys

import unreal

folder = str(Path(__file__).resolve().parent)
if folder not in sys.path:
    sys.path.insert(0, folder)
from alignment import solve

V = unreal.Vector
# Local center coordinates followed by tire radius, FL / FR / RL / RR.
WHEELS = ((140, -80, 36, 36), (140, 80, 36, 36),
          (-140, -80, 38, 38), (-140, 80, 38, 38))


def fit(world, origin, yaw=0, wheels=WHEELS, ignore=(), passes=4):
    """Trace the first blocking visibility surface. Return a pose without applying it."""
    if len(wheels) != 4 or passes < 1:
        raise ValueError("Four wheels and at least one pass required")
    radii = [w[3] for w in wheels]
    rot = unreal.Rotator(roll=0, pitch=0, yaw=yaw)
    z = origin.z

    def centers(rotation):
        transform = unreal.Transform(V(origin.x, origin.y, 0), rotation, V(1, 1, 1))
        return [transform.transform_location(V(*w[:3])) for w in wheels]

    def contacts(rotation, elevation):
        hits = []
        for i, center in enumerate(centers(rotation)):
            pivot = center + V(0, 0, elevation)
            hit = unreal.SystemLibrary.line_trace_single(
                world, pivot + V(0, 0, 400), pivot - V(0, 0, 600),
                unreal.TraceTypeQuery.TRACE_TYPE_QUERY1, True, list(ignore),
                unreal.DrawDebugTrace.NONE, True)
            if not hit or not hit.to_tuple()[0]:
                raise RuntimeError(f"No surface under wheel {i}")
            hits.append(hit.to_tuple()[4])
        return hits

    for _ in range(passes):
        fl, fr, rl, rr = contacts(rot, z)
        forward = (fl - rl) + (fr - rr)
        right = (fr - fl) + (rr - rl)
        if forward.length() < 0.01 or right.length() < 0.01:
            raise ValueError("Degenerate axle or track")
        rot = unreal.MathLibrary.make_rot_from_xy(forward, right)
        road = [p.z for p in contacts(rot, z)]
        z, gaps = solve(road, [p.z for p in centers(rot)], radii, rot.pitch, rot.roll)
    if not all(math.isfinite(g) for g in gaps):
        raise ValueError("Invalid fit")
    return V(origin.x, origin.y, z), rot, gaps
