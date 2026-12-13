"""One-off: re-encode a finished MP4 (with its sound) to a smaller 1280x720 H.264 + AAC web copy, with Blender's encoder.

    blender -b --factory-startup --python tools/encode_clip_with_sound.py -- <in.mp4> <out.mp4>

Keeps the source frame rate (60 fps) so the sound stays in sync.
"""
import sys
import bpy

argv = sys.argv[sys.argv.index("--") + 1:]
src, out = argv[0], argv[1]

scene = bpy.context.scene
se = scene.sequence_editor_create()
coll = se.strips if hasattr(se, "strips") else se.sequences
# Keep the clip's own colours: Blender's default (AgX) makes them duller.
scene.view_settings.view_transform = "Standard"
scene.render.fps = 60
scene.render.fps_base = 1
mv = coll.new_movie(name="mv", filepath=src, channel=1, frame_start=1)
snd = coll.new_sound(name="snd", filepath=src, channel=2, frame_start=1)
w = mv.elements[0].orig_width
mv.transform.scale_x = mv.transform.scale_y = 1280 / w

scene.frame_start = 1
scene.frame_end = mv.frame_final_end - 1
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
ff.constant_rate_factor = "MEDIUM"
ff.ffmpeg_preset = "BEST"
ff.gopsize = 60
ff.audio_codec = "AAC"
ff.audio_bitrate = 128
ff.audio_channels = "STEREO"
ff.audio_mixrate = 48000
scene.render.filepath = out
scene.render.use_file_extension = False
bpy.ops.render.render(animation=True)
print("WROTE", out, scene.frame_end)
