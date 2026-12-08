# Roda depois do script da cena: aplica as opções do workflow (motor, tamanho, fps, amostras).
import os
import bpy

sc = bpy.context.scene
motor = os.environ.get("MOTOR", "").strip()
if motor:
    try:
        sc.render.engine = motor
    except TypeError:
        opcoes = [e.identifier for e in bpy.types.RenderSettings.bl_rna.properties["engine"].enum_items]
        raise SystemExit(f"motor '{motor}' não existe nesta versão do Blender. Opções: {opcoes}")

sc.render.resolution_x = int(os.environ.get("LARGURA") or sc.render.resolution_x)
sc.render.resolution_y = int(os.environ.get("ALTURA") or sc.render.resolution_y)
sc.render.resolution_percentage = 100
sc.render.fps = int(os.environ.get("FPS") or sc.render.fps)
amostras = int(os.environ.get("AMOSTRAS") or 16)

if sc.render.engine == "CYCLES":
    sc.cycles.device = "CPU"
    sc.cycles.samples = amostras
    sc.cycles.use_denoising = True
elif sc.render.engine.startswith("BLENDER_EEVEE"):
    try:
        sc.eevee.taa_render_samples = amostras
    except Exception:
        pass

sc.render.image_settings.file_format = "PNG"
sc.render.film_transparent = False
print(f"[ajustes] motor={sc.render.engine} {sc.render.resolution_x}x{sc.render.resolution_y} fps={sc.render.fps} amostras={amostras}")
