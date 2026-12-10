import bpy, sys, json, math, random, os

argv = sys.argv
argv = argv[argv.index("--") + 1:] if "--" in argv else []
cfg = json.load(open(argv[0] if argv else "scenes.json"))

FPS = cfg.get("fps", 24)
W = cfg.get("width", 540)
H = cfg.get("height", 960)
SAMPLES = cfg.get("samples", 16)

bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene

def colored(color):
    m = bpy.data.materials.new("m")
    m.use_nodes = True
    m.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = color
    return m

# world light
world = bpy.data.worlds.new("w")
world.use_nodes = True
bg = world.node_tree.nodes["Background"]
bg.inputs["Color"].default_value = (0.6, 0.65, 0.75, 1)
bg.inputs["Strength"].default_value = 1.0
scene.world = world

# floor
bpy.ops.mesh.primitive_plane_add(size=40)
bpy.context.object.data.materials.append(colored((0.8, 0.8, 0.85, 1)))

# placeholder character (body + head)
bpy.ops.mesh.primitive_cylinder_add(radius=0.4, depth=1.2, location=(0, 0, 0.6))
bpy.context.object.data.materials.append(colored((0.1, 0.4, 0.9, 1)))
bpy.ops.mesh.primitive_uv_sphere_add(radius=0.3, location=(0, 0, 1.5))
bpy.context.object.data.materials.append(colored((1.0, 0.8, 0.6, 1)))

# sun
bpy.ops.object.light_add(type="SUN", location=(4, -4, 8))
bpy.context.object.data.energy = 4

# camera target
bpy.ops.object.empty_add(location=(0, 0, 1))
target = bpy.context.object

bpy.ops.object.camera_add(location=(0, -8, 1.8))
cam = bpy.context.object
scene.camera = cam
con = cam.constraints.new("TRACK_TO")
con.target = target
con.track_axis = "TRACK_NEGATIVE_Z"
con.up_axis = "UP_Y"

SIZE_K = {"wide": 1.3, "medium": 1.0, "close": 0.6}

def cam_pos(move, t):
    if move == "push_in":
        p = (0, -(9 - 5 * t), 1.7)
    elif move == "pull_out":
        p = (0, -(4 + 5 * t), 1.7)
    elif move == "orbit":
        a = math.radians(-60 + 120 * t)
        p = (7 * math.sin(a), -7 * math.cos(a), 1.8)
    elif move == "pan":
        p = (-3 + 6 * t, -7, 1.7)
    elif move == "shake":
        p = (random.uniform(-0.1, 0.1), -6 + random.uniform(-0.1, 0.1),
             1.7 + random.uniform(-0.1, 0.1))
    else:
        p = (0, -7, 1.7)
    return p

frame = 1
for sc in cfg["scenes"]:
    n = max(1, round(sc["duration"] * FPS))
    k = SIZE_K.get(sc.get("shot_size", "medium"), 1.0)
    for i in range(n):
        t = i / max(1, n - 1)
        p = cam_pos(sc["camera_move"], t)
        cam.location = (p[0] * k, p[1] * k, 1 + (p[2] - 1) * k)
        cam.keyframe_insert("location", frame=frame)
        frame += 1

scene.frame_start = 1
scene.frame_end = frame - 1
scene.render.fps = FPS
scene.render.engine = "CYCLES"
scene.cycles.device = "CPU"
scene.cycles.samples = SAMPLES
scene.cycles.use_denoising = False
scene.render.resolution_x = W
scene.render.resolution_y = H
scene.render.image_settings.file_format = "PNG"
scene.render.filepath = os.path.join(os.getcwd(), "out", "frame_")

bpy.ops.render.render(animation=True)
