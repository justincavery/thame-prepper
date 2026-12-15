"""Small modelling toolkit for the Society's rooms. Blender 4.5, Cycles."""

import functools
import random
from math import cos, pi, radians, sin

import bpy
from mathutils import Matrix, Vector
from paths import PHOTOS, PLATES, WORK

random.seed(19)
bpy.ops.wm.read_factory_settings(use_empty=True)
S = bpy.context.scene
objects = S.collection.objects


def lin(rgb):
    if type(rgb) != str:
        return rgb
    return tuple(((int(rgb[i : i + 2], 16) / 255 + 0.055) / 1.055) ** 2.4 for i in [0, 2, 4])


def material(name, col="eeeeee", rough=0.38, metal=0, emit=0, glass=0, bump=0, scale=120):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    p = shader(m)
    base = (*lin(col), 1)
    p.inputs["Base Color"].default_value = base
    p.inputs["Roughness"].default_value = rough
    p.inputs["Metallic"].default_value = metal
    if glass:
        p.inputs["Transmission Weight"].default_value = glass
        p.inputs["IOR"].default_value = 1.49
    if emit:
        p.inputs["Emission Color"].default_value = base
        p.inputs["Emission Strength"].default_value = emit
    if bump:
        t = m.node_tree
        n = t.nodes.new("ShaderNodeTexNoise")
        n.inputs["Scale"].default_value = scale
        geom = t.nodes.new("ShaderNodeNewGeometry")
        t.links.new(geom.outputs["Position"], n.inputs["Vector"])
        b = t.nodes.new("ShaderNodeBump")
        b.inputs["Distance"].default_value = bump
        b.inputs["Strength"].default_value = 0.3
        t.links.new(n.outputs["Fac"], b.inputs["Height"])
        t.links.new(b.outputs["Normal"], p.inputs["Normal"])
    return m


def shader(m):
    return next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED")


def bitmap(tree, path, data=False):
    tx = tree.nodes.new("ShaderNodeTexImage")
    tx.image = bpy.data.images.load(str(WORK / path), check_existing=True)
    if data:
        tx.image.colorspace_settings.name = "Non-Color"
    return tx


def photo(name, file, emit=0, rough=0.72):
    m = material(name, rough=rough)
    tree = m.node_tree
    tx = bitmap(tree, PLATES / file)
    p = shader(m)
    tree.links.new(tx.outputs[0], p.inputs["Base Color"])
    if emit:
        tree.links.new(tx.outputs[0], p.inputs["Emission Color"])
        p.inputs["Emission Strength"].default_value = emit
    return m


def grain(name, texture, tiling=1.0, adjust=(1.0, 1.0, 1.0), rough=0.45, strength=0.5, flip=False):
    m = material(name, rough=rough)
    p = shader(m)
    t = m.node_tree
    n = t.nodes.new
    link = t.links.new
    tx = bitmap(t, PHOTOS / (texture + ".jpg"))
    uv = n("ShaderNodeNewGeometry")
    mapping = n("ShaderNodeMapping")
    mapping.inputs["Scale"].default_value = tiling if type(tiling) == tuple else (tiling, tiling, tiling)
    if flip:
        mapping.inputs["Rotation"].default_value = (0, pi / 2, 0)
    link(uv.outputs["Position"], mapping.inputs["Vector"])
    tx.projection = "BOX"
    tx.projection_blend = 0.12
    link(mapping.outputs[0], tx.inputs[0])
    mx = n("ShaderNodeMixRGB")
    mx.blend_type = "MULTIPLY"
    mx.inputs[0].default_value = 1
    mx.inputs[2].default_value = (*adjust, 1)
    link(tx.outputs[0], mx.inputs[1])
    link(mx.outputs[0], p.inputs["Base Color"])
    if strength:
        b = n("ShaderNodeBump")
        b.inputs["Distance"].default_value = 0.018
        b.inputs["Strength"].default_value = strength
        link(tx.outputs[0], b.inputs["Height"])
        link(b.outputs[0], p.inputs["Normal"])
    return m


def put(name, geom, loc, rot=0):
    a = bpy.data.objects.new(name, geom)
    objects.link(a)
    a.location = loc
    a.rotation_euler = rot if type(rot) == tuple else (0, 0, radians(rot))
    return a


def geo(name, vs, fs, m, uvs=None, smooth=False):
    g = bpy.data.meshes.new(name)
    g.from_pydata(vs, [], fs)
    if m:
        g.materials.append(m)
    if uvs:
        layer = g.uv_layers.new()
        for loop in g.loops:
            layer.data[loop.index].uv = uvs[loop.vertex_index]
    if smooth:
        for poly in g.polygons:
            poly.use_smooth = True
    g.update()
    return g


@functools.lru_cache(None)
def cuboid(x, y, z, m):
    v = [
        (a * x / 2, b * y / 2, h * z / 2) for h in [-1, 1] for a, b in [(-1, -1), (1, -1), (1, 1), (-1, 1)]
    ]
    f = [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]
    return geo("Panel", v, f, m)


def bevel(a, size=0.006, n=2):
    if size:
        b = a.modifiers.new("Softened edges", "BEVEL")
        b.width = size
        b.segments = n
        b.harden_normals = True
    return a


def box(x, y, z, w, d, h, m, b=0.004, rot=0):
    return bevel(put(m.name, cuboid(w, d, h, m), (x, y, z), rot), b)


def picture(x, y, z, w, h, m, vertical=False, rot=0):
    v = [
        (a * w / 2, 0 if vertical else b * h / 2, b * h / 2 if vertical else 0)
        for a, b in [(-1, -1), (1, -1), (1, 1), (-1, 1)]
    ]
    g = geo(m.name, v, [(0, 1, 2, 3)], m, [(0, 0), (1, 0), (1, 1), (0, 1)])
    return put(m.name, g, (x, y, z), rot)


@functools.lru_cache(None)
def turn_mesh(name, profile, m, N):
    vs = []
    fs = []
    uv = []
    for j, (r, z) in enumerate(profile):
        for i in range(N):
            a = i * 2 * pi / N
            vs.append((r * cos(a), r * sin(a), z))
            uv.append((i / N, j / (len(profile) - 1)))
            if j:
                k = (j - 1) * N + i
                l = (j - 1) * N + (i + 1) % N
                fs.append((k, l, l + N, k + N))
    return geo(name, vs, fs, m, uv, True)


def turn(x, y, z, profile, m, rot=0, N=48):
    return put(m.name, turn_mesh(m.name, tuple(profile), m, N), (x, y, z), rot)


def rod(x, y, z, r, h, m, b=0.001, rot=0, N=24):
    b = min(r * 0.2, h * 0.2, b)
    return turn(
        x,
        y,
        z,
        [(0, -h / 2), (r - b, -h / 2), (r, -h / 2 + b), (r, h / 2 - b), (r - b, h / 2), (0, h / 2)],
        m,
        rot,
        N,
    )


def line(coords, r, m, n=2):
    curved = bpy.data.curves.new("Moulding", "CURVE")
    curved.dimensions = "3D"
    curved.bevel_depth = r
    curved.bevel_resolution = n
    spl = curved.splines.new("POLY")
    spl.points.add(len(coords) - 1)
    for pt, xyz in zip(spl.points, coords):
        pt.co = (*xyz, 1)
    curved.materials.append(m)
    return put(m.name, curved, (0, 0, 0))


@functools.lru_cache(None)
def ellipsoid(m, r, h, N):
    return turn_mesh(
        m.name,
        tuple((r * cos(theta), h * sin(theta)) for theta in [i * pi / 12 - pi / 2 for i in range(13)]),
        m,
        N,
    )


def orb(x, y, z, r, m, height=None, n=18):
    return put(m.name, ellipsoid(m, r, height or r, n), (x, y, z))


@functools.lru_cache(None)
def inventory(name):
    bpy.ops.object.select_all(action="DESELECT")
    bpy.ops.import_scene.gltf(filepath=str(WORK / "models" / name / (name + ".gltf")))
    parts = []
    for a in list(bpy.context.selected_objects):
        if a.type == "MESH":
            parts.append((a.name, a.data, a.matrix_world.copy()))
        bpy.data.objects.remove(a, do_unlink=True)
    return parts


def prop(name, x, y, z, scale=1, angle=0, part=None, origin=(0, 0, 0)):
    scl = scale if type(scale) == tuple else (scale, scale, scale)
    mat = (
        Matrix.Translation(Vector((x, y, z)))
        @ Matrix.Rotation(radians(angle), 4, "Z")
        @ Matrix.Diagonal((*scl, 1.0))
        @ Matrix.Translation(-Vector(origin))
    )
    parts = []
    for label, mesh, tx in inventory(name):
        if part and part not in label:
            continue
        a = put(label, mesh, (0, 0, 0))
        a.matrix_world = mat @ tx
        parts.append(a)
    return parts


def setmaterial(a, index, m):
    slot = a.material_slots[index]
    slot.link = "OBJECT"
    slot.material = m


def tint(m, f):
    m = m.copy()
    p = shader(m)
    t = m.node_tree
    node = t.nodes.new("ShaderNodeMixRGB")
    node.blend_type = "MULTIPLY"
    node.inputs[0].default_value = 1
    node.inputs[2].default_value = (*f, 1)
    i = p.inputs["Base Color"]
    if i.links:
        t.links.new(i.links[0].from_socket, node.inputs[1])
    else:
        node.inputs[1].default_value = i.default_value
    t.links.new(node.outputs[0], i)
    return m


def light(pos, W, size=0.15, color=(1.0, 0.51, 0.21), target=None, depth=None):
    v = bpy.data.lights.new("Bounce" if target else "Glow", type="AREA" if target else "POINT")
    a = put(v.name, v, pos)
    v.energy = W
    v.color = lin(color)
    if target:
        v.shape = "RECTANGLE" if depth else "DISK"
        v.size = size
        if depth:
            v.size_y = depth
        a.rotation_euler = (Vector(target) - Vector(pos)).to_track_quat("-Z", "Y").to_euler()
    else:
        v.shadow_soft_size = size
    return a


def lens(pos, target, mm=26, focus=None, aperture=2.8, shift=0):
    data = bpy.data.cameras.new("Society")
    a = put("Camera", data, pos)
    data.lens = mm
    a.rotation_euler = (Vector(target) - Vector(pos)).to_track_quat("-Z", "Y").to_euler()
    data.shift_y = shift
    if focus:
        data.dof.use_dof = True
        data.dof.focus_distance = (Vector(focus) - Vector(pos)).length
        data.dof.aperture_fstop = aperture
        data.dof.aperture_blades = 8
    S.camera = a


def render(name, w=960, h=540, samples=6, exposure=0.55, contrast="AgX - Medium High Contrast", clamp=6):
    S.render.engine = "CYCLES"
    S.cycles.device = "CPU"
    S.cycles.use_denoising = True
    S.cycles.samples = samples
    S.cycles.max_bounces = 7
    S.cycles.diffuse_bounces = 3
    S.cycles.glossy_bounces = 3
    S.cycles.transmission_bounces = 6
    S.cycles.transparent_max_bounces = 8
    S.cycles.caustics_reflective = False
    S.cycles.caustics_refractive = False
    S.cycles.sample_clamp_indirect = clamp
    S.cycles.use_adaptive_sampling = samples > 16
    if samples > 16:
        S.cycles.adaptive_threshold = 0.026
    S.render.image_settings.file_format = "PNG"
    S.render.image_settings.color_depth = "16"
    S.render.image_settings.color_mode = "RGB"
    S.render.resolution_x = w
    S.render.resolution_y = h
    S.render.resolution_percentage = 100
    S.view_settings.view_transform = "AgX"
    S.view_settings.look = contrast
    S.view_settings.exposure = exposure
    S.render.filepath = str(PLATES / (name + ".png"))
    print("Object count", len(objects))
    bpy.ops.render.render(write_still=True)


gold = material("Aged brass", "b27b3a", 0.26, 0.83, bump=0.00031)
polish = material("Gold leaf", "e3b362", 0.22, 0.91, bump=0.00012)
steel = material("Silver", "e5e3db", 0.16, 0.94, bump=0.00009)
ebony = material("Blackened steel", "242423", 0.34, 0.73)
wood = grain("Walnut", "walnut_veneer", (0.38, 0.38, 0.38), (0.66, 0.41, 0.29), 0.3, 0.16)
walnut = grain("Horizontal walnut", "walnut_veneer", (0.36, 0.36, 0.36), (0.8, 0.54, 0.35), 0.31, 0.1, True)
darkwood = grain("Smoked walnut", "walnut_veneer", (0.27, 0.27, 0.25), (0.25, 0.15, 0.13), 0.35, 0.2)
panel = material("Deep Brunswick", "193a34", 0.36, bump=0.00085)
lacquer = material("Olive lacquer", "283e32", 0.32, bump=0.00081)
black = material("Cast iron", "121615", 0.33, 0.16)
marble = grain("Bath stone", "plastered_wall_04", 0.57, (0.95, 0.87, 0.72), 0.37, 0.11)
lightstone = material("Limestone", "e9d8bd", 0.46, bump=0.0014)
glass = material("Crystal", "fcfcf8", 0.054, glass=1)
flame = material("Candlelight", "ffb355", 0.28, emit=26)
bulb = material("Incandescent", "ffd692", 0.28, emit=13)
linen = material("Parchment", "ffdda2", 0.76, emit=1.28, bump=0.0009)
tea = material("Vintage", "e5a041", 0.071, glass=0.91)
