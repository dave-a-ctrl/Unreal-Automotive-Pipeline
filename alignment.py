"""Vertical clearance step of a four-wheel placement solver. Units are cm."""
from math import cos, radians, isfinite


def solve(road, centers, radii, pitch=0, roll=0):
    """Use world-space wheel heights for an oriented body at zero elevation."""
    if any(len(values) != 4 for values in (road, centers, radii)):
        raise ValueError("Expected FL, FR, RL and RR")
    if not all(isfinite(x) for group in (road, centers, radii) for x in group):
        raise ValueError("Missing or invalid contact")
    if not (abs(pitch) < 89 and abs(roll) < 89 and min(radii) > 0):
        raise ValueError("Invalid orientation or tire radius")
    projection = cos(radians(pitch)) * cos(radians(roll))
    required = [z + radius / projection - center
                for z, center, radius in zip(road, centers, radii)]
    height = max(required)
    return height, [height - value for value in required]


if __name__ == "__main__":
    wheels = [35, 35, 37, 37]
    assert solve([0]*4, wheels, wheels) == (0, [0]*4)
    height, gaps = solve([1, 0, 1, 2], wheels, wheels)
    assert height == 2 and gaps == [1, 2, 1, 0]
    print("Body Z (cm)", height, "Wheel gaps (cm)", gaps)
