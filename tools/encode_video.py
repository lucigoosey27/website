"""One-off: encode the colony end shot frames to a small, muted 720p H.264 MP4 with Blender's built-in encoder.

    blender -b --factory-startup --python tools/encode_video.py -- <frames dir> <out.mp4>

Takes every other frame of the 60 fps sequence, so the result is 30 fps and the same 12 s.
"""
import sys
import os
import bpy

argv = sys.argv[sys.argv.index("--") + 1:]
frames_dir, out = argv[0], argv[1]
files = sorted(f for f in os.listdir(frames_dir) if f.lower().endswith(".jpg"))

scene = bpy.context.scene
se = scene.sequence_editor_create()
coll = se.strips if hasattr(se, "strips") else se.sequences
strip = coll.new_image(name="frames", filepath=os.path.join(frames_dir, files[0]), channel=1, frame_start=1)
for f in files[1:]:
    strip.elements.append(f)
# The frames are 3840x2160; scale the strip to fit the 1280x720 output (otherwise the VSE crops the centre).
strip.transform.scale_x = strip.transform.scale_y = 1280 / 3840

scene.frame_start = 1
scene.frame_end = len(files)
scene.frame_step = 2
scene.render.fps = 30
scene.render.resolution_x = 1280
scene.render.resolution_y = 720
scene.render.resolution_percentage = 100

im = scene.render.image_settings
if hasattr(im, "media_type"):
    im.media_type = "VIDEO"
im.file_format = "FFMPEG"
ff = scene.render.ffmpeg
ff.format = "MPEG4"
ff.codec = "H264"
ff.constant_rate_factor = "LOW"
ff.ffmpeg_preset = "BEST"
ff.gopsize = 30
ff.audio_codec = "NONE"
scene.render.filepath = out
scene.render.use_file_extension = False
bpy.ops.render.render(animation=True)
print("WROTE", out)
