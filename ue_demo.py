"""Run in a disposable, empty editor level. No map is saved."""
import json
from pathlib import Path
import sys
import unreal

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ue_placement import V, WHEELS, fit

actors = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
editor = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem)
world = editor.get_editor_world()


def shape(mesh, label, position, rotation, scale):
    asset = unreal.load_asset("/Engine/BasicShapes/" + mesh)
    obj = actors.spawn_actor_from_class(unreal.StaticMeshActor, position, rotation, transient=True)
    obj.static_mesh_component.set_static_mesh(asset)
    obj.static_mesh_component.set_collision_profile_name("BlockAll")
    obj.set_actor_label(label)
    obj.set_actor_scale3d(V(*scale))
    return obj


def run():
    if any(isinstance(o, unreal.StaticMeshActor) for o in actors.get_all_level_actors()):
        raise RuntimeError("Run this example in an empty level")
    slope = unreal.Rotator(roll=0, pitch=9, yaw=0)
    shape("Cube", "Road 09 deg", V(0, 0, -20), slope, (11, 6, 0.4))
    location, rotation, gaps = fit(world, V(0, 0, 0))
    assert abs(rotation.pitch - 9) < 0.05 and max(gaps) < 0.1, gaps
    result = dict(pitch_deg=round(rotation.pitch, 3), roll_deg=round(rotation.roll, 3),
                  origin_z_cm=round(location.z, 3), gaps_cm=[round(g, 3) for g in gaps])
    unreal.log("ROAD_RESULT " + json.dumps(result))
    transform = unreal.Transform(location, rotation, V(1, 1, 1))
    wheel_rot = unreal.MathLibrary.compose_rotators(unreal.Rotator(roll=90, pitch=0, yaw=0), rotation)
    for label, (x, y, z, radius) in zip(("FL", "FR", "RL", "RR"), WHEELS):
        shape("Cylinder", label, transform.transform_location(V(x, y, z)),
              wheel_rot, (radius/50, radius/50, .26))
    shape("Cube", "Chassis", transform.transform_location(V(0, 0, 58)), rotation, (4.4, 1.4, .45))
    shape("Cube", "Cabin", transform.transform_location(V(-18, 0, 102)), rotation, (2.1, 1.23, .43))
    return result


if __name__ == "__main__":
    run()
