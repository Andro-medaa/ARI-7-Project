"""Step 3: Generate Hinglish voiceovers (with subtle robotic EQ) and SFX via ElevenLabs."""

import os
import subprocess
from pathlib import Path
from dotenv import load_dotenv
from elevenlabs.client import ElevenLabs
from script_data import SCENES

load_dotenv()

ASSETS_AUDIO_DIR = Path("assets/audio")
ASSETS_AUDIO_DIR.mkdir(parents=True, exist_ok=True)

# Default ElevenLabs voice IDs (Charlie for playful youthful ARI-7, Rachel for System Alert)
VOICE_ARI7 = os.getenv("ELEVENLABS_VOICE_ARI7", "IKne3meq5aSn9XLyUdCD")
VOICE_SYSTEM = os.getenv("ELEVENLABS_VOICE_SYSTEM", "21m00Tcm4TlvDq8ikWAM")


def get_client() -> ElevenLabs:
    api_key = os.getenv("ELEVENLABS_API_KEY")
    if not api_key:
        raise RuntimeError("ELEVENLABS_API_KEY is missing in .env")
    return ElevenLabs(api_key=api_key)


def apply_robotic_filter(raw_path: Path, out_path: Path) -> None:
    """Apply a subtle, cute robotic EQ/flanger effect using FFmpeg."""
    cmd = [
        "ffmpeg", "-y", "-i", str(raw_path),
        "-af", "acompressor,aecho=0.8:0.88:12:0.35,highpass=f=220",
        str(out_path),
    ]
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def generate_dialogue(client: ElevenLabs, scene: dict) -> None:
    for idx, line in enumerate(scene["dialogues"], start=1):
        speaker = line["speaker"]
        raw_path = ASSETS_AUDIO_DIR / f"scene_{scene['id']}_vo_{idx}_{speaker}_raw.mp3"
        final_path = ASSETS_AUDIO_DIR / f"scene_{scene['id']}_vo_{idx}_{speaker}.mp3"

        if final_path.exists():
            print(f"[SKIP] {final_path} already exists.")
            continue

        voice_id = VOICE_ARI7 if speaker == "ari7" else VOICE_SYSTEM
        print(f"[ELEVENLABS VO] Scene {scene['id']} ({speaker}): {line['text'][:40]}...")

        audio_stream = client.text_to_speech.convert(
            text=line["text"],
            voice_id=voice_id,
            model_id="eleven_multilingual_v2",
            output_format="mp3_44100_128",
        )
        with open(raw_path, "wb") as f:
            for chunk in audio_stream:
                f.write(chunk)

        if speaker == "ari7":
            apply_robotic_filter(raw_path, final_path)
            raw_path.unlink(missing_ok=True)
        else:
            raw_path.rename(final_path)

        print(f"[SAVED] {final_path}")


def generate_sfx(client: ElevenLabs, scene: dict) -> None:
    sfx_path = ASSETS_AUDIO_DIR / f"scene_{scene['id']}_sfx.mp3"
    if sfx_path.exists():
        print(f"[SKIP] {sfx_path} already exists.")
        return

    print(f"[ELEVENLABS SFX] Scene {scene['id']}: {scene['sfx_prompt'][:45]}...")
    sfx_stream = client.text_to_sound_effects.convert(
        text=scene["sfx_prompt"],
        duration_seconds=min(float(scene["duration"]), 22.0),
        prompt_influence=0.4,
    )
    with open(sfx_path, "wb") as f:
        for chunk in sfx_stream:
            f.write(chunk)
    print(f"[SAVED] {sfx_path}")


def main() -> None:
    client = get_client()
    for scene in SCENES:
        generate_dialogue(client, scene)
        generate_sfx(client, scene)
    print("\nStep 3 complete! All voiceovers and SFX saved in assets/audio/.")


if __name__ == "__main__":
    main()
