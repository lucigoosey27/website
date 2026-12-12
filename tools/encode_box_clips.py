"""One-off: the five muted clips in the Tiny Conquerors page's boxes (the same captures as the itch.io page's GIFs).

1. python tools/encode_box_clips.py prepare <the capture's r3 folder> <work folder>
       raw RGB frames and map stills to numbered PNGs, plus a poster JPEG for each clip in assets/img/ (needs Pillow)
2. blender -b --factory-startup --python tools/encode_box_clips.py -- <work folder>
       PNGs to assets/video/box-*.mp4

The frames come from the game project's Logs/Checks_12dec_itch/r3 (Unity Import, 12 Dec 2026): cleaner and smaller than
converting the 256-colour GIFs.
"""
import glob
import os
import sys

SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# name: (source, width, height, frames per second as (fps, fps_base), poster frame)
CLIPS = {
    "grow": ("grow2_raw", 960, 540, (25, 3), -1),
    "army": ("army4_trim", 960, 540, (10, 1), 20),
    "campaign": ("campaign_join", 640, 360, (10, 1), 12),
    "maps": ("maps", 960, 540, (10, 1), 0),
    "comfort": ("comfort/raw3", 960, 540, (10, 1), 0),
}
MAP_HOLD = 15  # each map still stays up for 1.5 s


def prepare(src, work):
    from PIL import Image
    for name, (folder, w, h, _, poster) in CLIPS.items():
        if name == "maps":
            stills = [Image.open(f).convert("RGB").resize((w, h), Image.LANCZOS) for f in sorted(glob.glob(f"{src}/maps/map*.png"))]
            frames = [s for s in stills for _ in range(MAP_HOLD)]
        else:
            frames = [Image.frombytes("RGB", (w, h), open(f, "rb").read()) for f in sorted(glob.glob(f"{src}/{folder}/*.rgb"))]
        os.makedirs(f"{work}/{name}", exist_ok=True)
        for i, im in enumerate(frames, 1):
            im.save(f"{work}/{name}/{i:04d}.png", compress_level=1)
        frames[poster].save(f"{SITE}/assets/img/box-{name}-poster.jpg", quality=80, optimize=True, progressive=True)
        print(name, len(frames), "frames")


def encode(work):
    import bpy
    for name, (_, w, h, (fps, base), _) in CLIPS.items():
        files = sorted(os.listdir(f"{work}/{name}"))
        bpy.ops.wm.read_factory_settings(use_empty=True)
        sc = bpy.context.scene
        sc.view_settings.view_transform = "Standard"
        se = sc.sequence_editor_create()
        strip = se.strips.new_image(name=name, filepath=f"{work}/{name}/{files[0]}", channel=1, frame_start=1)
        for f in files[1:]:
            strip.elements.append(f)
        strip.frame_final_duration = len(files)
        sc.frame_start, sc.frame_end = 1, len(files)
        r = sc.render
        r.fps, r.fps_base = fps, base
        r.resolution_x, r.resolution_y, r.resolution_percentage = w, h, 100
        r.image_settings.media_type = "VIDEO"
        r.image_settings.file_format = "FFMPEG"
        ff = r.ffmpeg
        ff.format, ff.codec, ff.audio_codec = "MPEG4", "H264", "NONE"
        ff.constant_rate_factor, ff.ffmpeg_preset, ff.gopsize = "MEDIUM", "BEST", 30
        r.use_file_extension = False
        r.filepath = f"{SITE}/assets/video/box-{name}.mp4"
        bpy.ops.render.render(animation=True)
        print("WROTE", r.filepath, os.path.getsize(r.filepath))


if sys.argv[1:2] == ["prepare"]:
    prepare(sys.argv[2], sys.argv[3])
else:
    encode(os.path.abspath(sys.argv[sys.argv.index("--") + 1]))
