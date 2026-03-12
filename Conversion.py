import glob
import os
from rlottie_python import LottieAnimation
from PIL import Image

input_folder = "stickers"
output_folder = "stickers_gif"
os.makedirs(output_folder, exist_ok=True)

for json_file in glob.glob(f"{input_folder}/*.json"):
    name = os.path.splitext(os.path.basename(json_file))[0]
    out_path = f"{output_folder}/{name}.gif"
    try:
        anim = LottieAnimation.from_file(json_file)
        width, height = anim.lottie_animation_get_size()
        total_frames = anim.lottie_animation_get_totalframe()
        fps = anim.lottie_animation_get_framerate()
        duration = int(1000 / fps)

        frames = []
        for i in range(total_frames):
            frame = anim.lottie_animation_render(i, (width, height))
            img = Image.fromarray(frame).convert("RGBA")
            frames.append(img)

        frames[0].save(
            out_path,
            save_all=True,
            append_images=frames[1:],
            loop=0,
            duration=duration,
            disposal=2
        )
        print(f"✅ {name}.gif ({total_frames} frames)")
        anim.lottie_animation_destroy()
    except Exception as e:
        print(f"❌ {name} : {e}")