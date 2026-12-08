# Cena mínima só para validar o pipeline: um cubo girando (quadros 1 a 60).
import math
import bpy

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.frame_start, sc.frame_end = 1, 60

bpy.ops.mesh.primitive_cube_add(size=2, location=(0, 0, 0))
cubo = bpy.context.object
mat = bpy.data.materials.new("cor")
mat.diffuse_color = (1.0, 0.42, 0.29, 1.0)
cubo.data.materials.append(mat)
cubo.rotation_euler = (0, 0, 0)
cubo.keyframe_insert("rotation_euler", frame=1)
cubo.rotation_euler = (0, 0, math.radians(360))
cubo.keyframe_insert("rotation_euler", frame=60)

bpy.ops.object.camera_add(location=(0, -8, 3))
cam = bpy.context.object
cam.rotation_euler = (math.radians(70), 0, 0)
sc.camera = cam

bpy.ops.object.light_add(type="SUN", location=(3, -3, 6))
bpy.context.object.data.energy = 3

sc.world = bpy.data.worlds.new("fundo")
sc.world.color = (0.05, 0.05, 0.08)
