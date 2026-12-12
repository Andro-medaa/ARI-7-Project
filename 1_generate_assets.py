"""Step 1: Generate character reference sheets and 9:16 scene keyframes using Google Imagen."""

import os
from pathlib import Path
from dotenv import load_dotenv
from google import genai
from google.genai import types
from script_data import CHARACTER_ARI7, CHARACTER_ELENA, MASTER_STYLE, SCENES

load_dotenv()

ASSETS_IMG_DIR = Path("assets/images")
ASSETS_IMG_DIR.mkdir(parents=True, exist_ok=True)


def get_client() -> genai.Client:
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("GEMINI_API_KEY is missing in .env")
    return genai.Client(api_key=api_key)


def generate_image(client: genai.Client, prompt: str, out_path: Path, aspect_ratio: str = "9:16") -> None:
    if out_path.exists():
        print(f"[SKIP] {out_path} already exists.")
        return

    print(f"[IMAGEN] Generating {out_path.name}...")
    result = client.models.generate_images(
        model="imagen-3.0-generate-002",
        prompt=prompt,
        config=types.GenerateImagesConfig(
            number_of_images=1,
            aspect_ratio=aspect_ratio,
            output_mime_type="image/png",
        ),
    )
    image_bytes = result.generated_images[0].image.image_bytes
    out_path.write_bytes(image_bytes)
    print(f"[SAVED] {out_path}")


def main() -> None:
    client = get_client()

    # Character reference sheets
    generate_image(
        client,
        f"{MASTER_STYLE} Character turnaround sheet of {CHARACTER_ARI7} Front, side, and expressive face views on a clean dark space background.",
        ASSETS_IMG_DIR / "char_ari7_sheet.png",
        aspect_ratio="9:16",
    )
    generate_image(
        client,
        f"{MASTER_STYLE} Character portrait of {CHARACTER_ELENA} Holographic blue glow.",
        ASSETS_IMG_DIR / "char_elena_sheet.png",
        aspect_ratio="9:16",
    )

    # Scene keyframes
    for scene in SCENES:
        out_path = ASSETS_IMG_DIR / f"scene_{scene['id']}_{scene['name']}.png"
        generate_image(client, scene["image_prompt"], out_path, aspect_ratio="9:16")

    print("\nStep 1 complete! Review images in assets/images/ before running Step 2.")


if __name__ == "__main__":
    main()
