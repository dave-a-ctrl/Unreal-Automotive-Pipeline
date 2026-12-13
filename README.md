# Unreal Automotive Pipeline

![A two-centimeter chassis lift clears the road at all four tires](media/demo.gif)

[Video · 6 seconds](media/demo.mp4) · [Still image](media/cover.png) · [Portfolio](https://github.com/dave-a-ctrl/dave-a-ctrl)

A production study in placing a vehicle on a mountain road, choosing camera positions and checking the resulting frames. This repository includes the numerical wheel-clearance step, isolated from the Unreal Editor.

~~~mermaid
flowchart LR
    A[Blender mesh audit] --> B[Vehicle rig]
    B --> C[Road traces]
    C --> D[Camera previews]
    D --> E[Selected path-traced views]
    E --> F[Image fidelity review]
~~~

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
