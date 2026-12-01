"""Blender helper kit for short-maker 3D shots.

Run a shot script with:   blender -b -P shot.py -- still 1 45 90      (preview stills of those frames)
                          blender -b -P shot.py -- video              (the whole shot as an MP4)

A shot script puts this file's folder on sys.path, then:

    import blender_kit as k
    k.new_scene(seconds=4)                      # 1080x1920, 30 fps, lights, floor, camera
    coin = k.cylinder('coin', r=1, h=.14, mat=k.metal(k.GOLD), bevel=.03)
    k.key(coin, 1, loc=(0, 0, .07)); k.key(coin, 40, loc=(0, 0, 3), rot=(6.28, 0, 0)); ...
    k.look(cam_from=(0, -9, 3), cam_to=(0, 0, 1), frame=1)
    k.render(__file__)

Everything is keyframed, so a frame is always the same picture. Units are metres, Z is up, frames start at 1.
"""
import bpy, math, os, sys
from mathutils import Vector

FPS = 30
# series palette (linear-ish RGB tuples)
NAVY = (0.012, 0.016, 0.07)
INK = (0.87, 0.89, 1.0)
TEAL = (0.035, 0.75, 0.55)
RED = (1.0, 0.07, 0.15)
GOLD = (1.0, 0.58, 0.07)
BLUE = (0.10, 0.33, 1.0)
VIOLET = (0.47, 0.26, 1.0)
WHITE = (0.9, 0.9, 0.92)


def _set(obj, name, value):
    """Set an attribute only if this Blender version has it."""
    try:
        setattr(obj, name, value)
        return True
    except Exception:
        return False


def new_scene(seconds=4, bg=NAVY, floor=True, floor_color=(0.012, 0.016, 0.07), samples=48):
    """Empty the file and set up render size, world, three lights, a glossy floor and a camera."""
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    sc.render.engine = 'BLENDER_EEVEE' if 'BLENDER_EEVEE' in _engines() else 'BLENDER_EEVEE_NEXT'
    sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = 1080, 1920, 100
    sc.render.fps = FPS
    sc.frame_start, sc.frame_end = 1, int(round(seconds * FPS))
    ee = sc.eevee
    for name, value in (('taa_render_samples', samples), ('use_raytracing', True), ('use_shadows', True),
                        ('use_gtao', True), ('use_soft_shadows', True)):
        _set(ee, name, value)
    _set(sc.view_settings, 'view_transform', 'Standard')  # keeps the palette as saturated as the 2D scenes
    w = bpy.data.worlds.new('world'); sc.world = w; w.use_nodes = True
    # the camera sees the flat navy backdrop; reflections and bounce light see a brighter studio colour
    nt = w.node_tree; b = nt.nodes.get('Background'); out = nt.nodes.get('World Output')
    b.inputs[0].default_value = (*bg, 1); b.inputs[1].default_value = 1.0
    env = nt.nodes.new('ShaderNodeBackground'); env.inputs[0].default_value = (0.42, 0.48, 0.85, 1); env.inputs[1].default_value = 0.3
    lp = nt.nodes.new('ShaderNodeLightPath'); mix = nt.nodes.new('ShaderNodeMixShader')
    nt.links.new(lp.outputs['Is Camera Ray'], mix.inputs[0]); nt.links.new(env.outputs[0], mix.inputs[1])
    nt.links.new(b.outputs[0], mix.inputs[2]); nt.links.new(mix.outputs[0], out.inputs['Surface'])
    # a big soft panel overhead, invisible to the camera, so metal and gloss have something bright to reflect
    bpy.ops.mesh.primitive_plane_add(size=14, location=(0, -2, 11)); sb = bpy.context.object; sb.name = 'softbox'
    sb.data.materials.append(glow(WHITE, 2.5)); sb.visible_camera = False
    light('key', 'AREA', (4, -5, 7), 900, WHITE, size=5)
    light('rim_teal', 'AREA', (-6, 3, 4), 700, TEAL, size=4)
    light('rim_red', 'AREA', (6, 4, 2.5), 450, RED, size=4)
    if floor:
        bpy.ops.mesh.primitive_plane_add(size=80, location=(0, 0, 0))
        f = bpy.context.object; f.name = 'floor'; f.data.materials.append(plastic(floor_color, rough=.32))
    cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); sc.collection.objects.link(cam); sc.camera = cam
    cam.data.lens = 30; cam.data.sensor_fit = 'VERTICAL'  # the 9:16 frame is narrow: about 3.5 m wide at 10 m with this lens
    tgt = bpy.data.objects.new('cam_target', None); sc.collection.objects.link(tgt)
    c = cam.constraints.new('TRACK_TO'); c.target = tgt; c.track_axis = 'TRACK_NEGATIVE_Z'; c.up_axis = 'UP_Y'
    look((0, -9, 3.2), (0, 0, 1), frame=1)
    return sc


def _engines():
    return [e.identifier for e in bpy.types.RenderSettings.bl_rna.properties['engine'].enum_items]


def light(name, kind, loc, power, color=WHITE, size=3):
    d = bpy.data.lights.new(name, kind); d.energy = power; d.color = color
    if kind == 'AREA':
        d.size = size
    o = bpy.data.objects.new(name, d); bpy.context.scene.collection.objects.link(o); o.location = loc
    o.rotation_euler = (Vector((0, 0, 0)) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    return o


# ---------- materials ----------
def _mat(name, color, rough, metal, emit=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    p = m.node_tree.nodes.get('Principled BSDF')
    p.inputs['Base Color'].default_value = (*color, 1)
    p.inputs['Roughness'].default_value = rough
    p.inputs['Metallic'].default_value = metal
    if emit:
        for key in ('Emission Color', 'Emission'):
            if key in p.inputs:
                p.inputs[key].default_value = (*color, 1); break
        if 'Emission Strength' in p.inputs:
            p.inputs['Emission Strength'].default_value = emit
    return m


def plastic(color, rough=.35):
    return _mat('plastic', color, rough, 0)


def metal(color, rough=.25):
    return _mat('metal', color, rough, 1)


def glow(color, strength=6):
    return _mat('glow', color, .4, 0, strength)


# ---------- objects ----------
def _finish(o, name, mat, bevel):
    o.name = name
    if mat:
        o.data.materials.append(mat)
    if bevel:
        b = o.modifiers.new('bevel', 'BEVEL'); b.width = bevel; b.segments = 4
        _set(b, 'limit_method', 'ANGLE')
    try:
        bpy.ops.object.shade_smooth()
        _set(o.data, 'use_auto_smooth', True)
        bpy.ops.object.shade_auto_smooth()
    except Exception:
        pass
    return o


def box(name, size=(1, 1, 1), loc=(0, 0, 0), mat=None, bevel=.04):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc)
    o = bpy.context.object; o.scale = size
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    return _finish(o, name, mat, bevel)


def cylinder(name, r=1, h=1, loc=(0, 0, 0), mat=None, bevel=.03, verts=96):
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=h, vertices=verts, location=loc)
    return _finish(bpy.context.object, name, mat, bevel)


def sphere(name, r=1, loc=(0, 0, 0), mat=None):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, segments=64, ring_count=32, location=loc)
    return _finish(bpy.context.object, name, mat, 0)


def text(name, s, size=1, loc=(0, 0, 0), mat=None, depth=.08, rot=(math.pi / 2, 0, 0)):
    """Extruded 3D text, centred, standing up and facing the default camera."""
    c = bpy.data.curves.new(name, 'FONT'); c.body = s; c.size = size; c.extrude = depth
    c.align_x = 'CENTER'; c.align_y = 'CENTER'; c.bevel_depth = size * .012
    o = bpy.data.objects.new(name, c); bpy.context.scene.collection.objects.link(o)
    o.location = loc; o.rotation_euler = rot
    if mat:
        c.materials.append(mat)
    return o


# ---------- animation ----------
def key(o, frame, loc=None, rot=None, scale=None, ease='BEZIER'):
    """Keyframe any of location, rotation (radians) and scale at a frame."""
    for prop, val in (('location', loc), ('rotation_euler', rot), ('scale', scale)):
        if val is None:
            continue
        if prop == 'scale' and not hasattr(val, '__len__'):
            val = (val, val, val)
        setattr(o, prop, val); o.keyframe_insert(prop, frame=frame)
    try:
        for fc in o.animation_data.action.fcurves:
            for kp in fc.keyframe_points:
                if abs(kp.co.x - frame) < .5:
                    kp.interpolation = ease
    except Exception:
        pass  # newer action layouts: default easing is fine


def look(cam_from, cam_to, frame, lens=None):
    """Keyframe the camera position and the point it looks at."""
    sc = bpy.context.scene; cam = sc.camera; tgt = bpy.data.objects['cam_target']
    key(cam, frame, loc=cam_from); key(tgt, frame, loc=cam_to)
    if lens:
        cam.data.lens = lens; cam.data.keyframe_insert('lens', frame=frame)


def focus(on, fstop=2.0):
    """Shallow depth of field focused on an object."""
    d = bpy.context.scene.camera.data.dof; d.use_dof = True; d.focus_object = on; d.aperture_fstop = fstop


# ---------- render ----------
def render(script_path):
    """Render per the command line: '-- still 1 45 90' or '-- video'. Output goes beside the shot script."""
    args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else ['still', '1']
    sc = bpy.context.scene; base = os.path.splitext(os.path.abspath(script_path))[0]
    if args[0] == 'still':
        im = sc.render.image_settings
        _set(im, 'media_type', 'IMAGE'); im.file_format = 'JPEG'; im.quality = 88
        sc.render.resolution_percentage = 50  # previews are half size and fast
        for f in [int(a) for a in args[1:]] or [1]:
            sc.frame_set(f); sc.render.filepath = '%s_f%03d.jpg' % (base, f); bpy.ops.render.render(write_still=True)
            print('STILL', sc.render.filepath)
    else:
        im = sc.render.image_settings
        _set(im, 'media_type', 'VIDEO'); im.file_format = 'FFMPEG'
        ff = sc.render.ffmpeg; ff.format = 'MPEG4'; ff.codec = 'H264'; ff.audio_codec = 'NONE'
        ff.constant_rate_factor = 'MEDIUM'; ff.gopsize = 1  # every frame a keyframe, so the page can seek exactly
        _set(ff, 'max_b_frames', 0)
        sc.render.filepath = base + '.mp4'
        bpy.ops.render.render(animation=True)
        print('VIDEO', sc.render.filepath, sc.frame_end, 'frames')
