"""Step 2: Animate 9:16 scene keyframes into video clips using Google Veo."""

import os
import time
from pathlib import Path
from dotenv import load_dotenv
from google import genai
from google.genai import types
from script_data import SCENES

load_dotenv()

ASSETS_IMG_DIR = Path("assets/images")
ASSETS_VID_DIR = Path("assets/videos")
ASSETS_VID_DIR.mkdir(parents=True, exist_ok=True)


def get_client() -> genai.Client:
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("GEMINI_API_KEY is missing in .env")
    return genai.Client(api_key=api_key)


def generate_scene_video(client: genai.Client, scene: dict) -> None:
    img_path = ASSETS_IMG_DIR / f"scene_{scene['id']}_{scene['name']}.png"
    vid_path = ASSETS_VID_DIR / f"scene_{scene['id']}_{scene['name']}.mp4"

    if vid_path.exists():
        print(f"[SKIP] {vid_path} already exists.")
        return

    if not img_path.exists():
        raise FileNotFoundError(f"Keyframe not found: {img_path}. Run 1_generate_assets.py first.")

    print(f"[VEO] Starting video generation for Scene {scene['id']} ({scene['name']})...")
    image = types.Image.from_file(location=str(img_path))

    operation = client.models.generate_videos(
        model="veo-2.0-generate-001",
        prompt=scene["video_prompt"],
        image=image,
        config=types.GenerateVideosConfig(
            aspect_ratio="9:16",
            number_of_videos=1,
        ),
    )

    while not operation.done:
        print(f"  ...waiting for Scene {scene['id']} Veo render...")
        time.sleep(10)
        operation = client.operations.get(operation)

    if not operation.response or not operation.response.generated_videos:
        raise RuntimeError(f"Veo failed to generate video for Scene {scene['id']}: {operation.error}")

    generated_video = operation.response.generated_videos[0]
    client.files.download(file=generated_video.video)
    generated_video.video.save(str(vid_path))
    print(f"[SAVED] {vid_path}")


def main() -> None:
    client = get_client()
    for scene in SCENES:
        generate_scene_video(client, scene)
    print("\nStep 2 complete! All scene clips saved in assets/videos/.")


if __name__ == "__main__":
    main()
