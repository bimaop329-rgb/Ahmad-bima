# small helpers that house.py, bus.py, market.py and bath.py share
from kit import *
import bpy
def put_(o): bpy.context.scene.collection.objects.link(o); return o
def lamp(loc, to, col, e, size): l = bpy.data.lights.new('l', 'AREA'); l.color = srgb(col); l.energy = e; l.size = size; o = put_(bpy.data.objects.new('l', l)); o.location = loc; o.rotation_euler = (Vector(to) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); o.visible_camera = False
def bulb(loc, col, e, r=.06): l = bpy.data.lights.new('p', 'POINT'); l.color = srgb(col); l.energy = e; l.shadow_soft_size = r; o = put_(bpy.data.objects.new('p', l)); o.location = loc
def world(col, k): W = bpy.data.worlds.new('w'); bpy.context.scene.world = W; W.use_nodes = True; bg = next(x for x in W.node_tree.nodes if x.type == 'BACKGROUND'); bg.inputs[0].default_value = (*srgb(col), 1); bg.inputs[1].default_value = k
def text(s, size, m, loc, rot=(math.pi / 2, 0, 0), ex=.004): c = bpy.data.curves.new('t', 'FONT'); c.body, c.size, c.extrude, c.align_x, c.align_y = s, size, ex, 'CENTER', 'CENTER'; c.materials.append(m); o = put_(bpy.data.objects.new('t', c)); o.location = loc; o.rotation_euler = rot; return o
def finish(OUT, SC, SPP, cam, SD, sn, **info): AT, LK, FOV = cam; wide = math.degrees(2 * math.atan(math.tan(math.radians(FOV / 2)) * 1.15)); camera(AT, LK, wide, 2208, 1242, SC); plates(OUT, SPP, dict(at=[AT[0], AT[2], -AT[1]], look=[LK[0], LK[2], -LK[1]], fov=FOV, plate=wide, sun=[SD[0], SD[2], -SD[1]], **info), sn)
