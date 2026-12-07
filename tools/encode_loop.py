"""One-off: cut a short, muted, cropped gallery loop from a 3840x2160 60 fps marketing clip, with Blender's encoder.

    blender -b --factory-startup --python tools/encode_loop.py -- <in.mp4> <out.mp4> <centre x> <centre y> <first frame> <last frame>

Crops the 1600x900 region centred on (x, y) of the 4K frame, scales it to 1280x720, and keeps every other frame (30 fps).
"""
import os
import sys
import bpy

a = sys.argv[sys.argv.index("--") + 1:]
src, out = a[0], os.path.abspath(a[1])
cx, cy, f0, f1 = (int(x) for x in a[2:6])

sc = bpy.context.scene
sc.render.fps = 60
se = sc.sequence_editor_create()
coll = se.strips if hasattr(se, "strips") else se.sequences
mv = coll.new_movie(name="mv", filepath=src, channel=1, frame_start=1)
s = 1280 / 1600
mv.transform.scale_x = mv.transform.scale_y = s
mv.transform.offset_x = (1920 - cx) * s
mv.transform.offset_y = (cy - 1080) * s

sc.frame_start, sc.frame_end, sc.frame_step = f0, f1, 2
sc.render.fps = 30
sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = 1280, 720, 100

im = sc.render.image_settings
if hasattr(im, "media_type"):
    im.media_type = "VIDEO"
im.file_format = "FFMPEG"
ff = sc.render.ffmpeg
ff.format = "MPEG4"
ff.codec = "H264"
ff.constant_rate_factor = "LOW"
ff.ffmpeg_preset = "BEST"
ff.gopsize = 30
ff.audio_codec = "NONE"
sc.render.filepath = out
sc.render.use_file_extension = False
bpy.ops.render.render(animation=True)
print("WROTE", out)
