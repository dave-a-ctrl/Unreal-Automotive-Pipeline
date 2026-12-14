# Unreal Automotive Pipeline · Wheel clearance

[![Wheel clearance](https://github.com/dave-a-ctrl/Unreal-Automotive-Pipeline/actions/workflows/checks.yml/badge.svg?branch=main)](https://github.com/dave-a-ctrl/Unreal-Automotive-Pipeline/actions/workflows/checks.yml)

![A two-centimeter chassis lift clears the road at all four tires](media/demo.gif)

[Video · 6 seconds](media/demo.mp4) · [Still image](media/cover.png) · [Portfolio](https://github.com/dave-a-ctrl/dave-a-ctrl)

How high should a rigid car sit on an uneven road? Run [alignment.py](alignment.py) with Python to inspect the clearance at each tire. The diagram shows where this calculation fits into a larger Unreal Engine production.

~~~mermaid
flowchart LR
    A[Blender mesh audit] --> B[Vehicle rig]
    B --> C[Road traces]
    C --> D[Camera previews]
    D --> E[Selected path-traced views]
    E --> F[Image fidelity review]
~~~

## My contribution

I investigated wheel penetration on sloped roads. I used the highest of four required chassis positions and kept the remaining gaps visible for review. This repository isolates that calculation from the editor.

## Why the wheels sank

Placing the body from the lowest road sample left tires inside the road on slopes. In one internal test of 72 poses, 263 of 288 wheel contacts were below the surface. The deepest penetration was 16.8 cm. After the placement changes, measured gaps ranged from 0 to 1.11 cm. These figures come from a single production scene.

## Reproduce the clearance step

~~~sh
python alignment.py
~~~

The synthetic example uses road heights of 1, 0, 1 and 2 cm. It raises the chassis by 2 cm and leaves gaps of 1, 2, 1 and 0 cm. A rigid chassis cannot always touch four points on an uneven surface.

1. In Unreal, trace vertically under each wheel and reject hits outside the road actor.
2. Build the forward direction from axle midpoints and the right direction from the two side midpoints. Recompute the wheel positions with this rotation.
3. For each wheel, compute the body height needed to clear the road. Use the maximum of the four constraints. The cosine correction approximates tire contact on a locally planar slope.
4. Repeat the traces after rotation, then check the final gaps before rendering.

The Python example assumes the orientation and contacts are already known. It does not simulate suspension or include the editor project, vehicle assets or production automation. AI assisted with scripting and documentation.

## Tests

Run `python -m unittest -v` from the repository root.

## Usage rights

The [MIT license](LICENSE) covers my Python code, tests and original code examples. Documentation, artwork, images and video are excluded from the code license. All rights reserved where applicable. Third-party components retain their own licenses.
