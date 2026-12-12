"""Step 4: Assemble 45s 9:16 video with mixed audio, viral subtitles, and end card."""

from pathlib import Path
from moviepy import (
    AudioFileClip,
    ColorClip,
    CompositeAudioClip,
    CompositeVideoClip,
    TextClip,
    VideoFileClip,
    concatenate_videoclips,
)
from script_data import END_CARD_TEXT, SCENES

ASSETS_VID_DIR = Path("assets/videos")
ASSETS_AUDIO_DIR = Path("assets/audio")
OUTPUT_DIR = Path("output")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

TARGET_W, TARGET_H = 1080, 1920


def fit_clip_to_duration(clip: VideoFileClip, target_duration: float) -> VideoFileClip:
    """Trim or loop/speed-adjust a Veo clip to match the exact scene duration."""
    if clip.duration >= target_duration:
        return clip.subclipped(0, target_duration)
    speed_factor = clip.duration / target_duration
    return clip.with_speed_scaled(speed_factor).subclipped(0, target_duration)


def build_subtitle_clip(text: str, start: float, duration: float) -> TextClip:
    """Create a bold, high-contrast viral Shorts/Reels subtitle clip."""
    txt = TextClip(
        text=text,
        font="Arial-Bold",
        font_size=54,
        color="white",
        stroke_color="black",
        stroke_width=4,
        method="caption",
        size=(TARGET_W - 120, None),
        text_align="center",
    )
    return txt.with_position(("center", int(TARGET_H * 0.70))).with_start(start).with_duration(duration)


def assemble_scene(scene: dict) -> CompositeVideoClip:
    vid_path = ASSETS_VID_DIR / f"scene_{scene['id']}_{scene['name']}.mp4"
    if not vid_path.exists():
        raise FileNotFoundError(f"Missing video clip: {vid_path}")

    duration = float(scene["duration"])
    video = VideoFileClip(str(vid_path)).resized((TARGET_W, TARGET_H))
    video = fit_clip_to_duration(video, duration)

    audio_layers = []
    sfx_path = ASSETS_AUDIO_DIR / f"scene_{scene['id']}_sfx.mp3"
    if sfx_path.exists():
        sfx = AudioFileClip(str(sfx_path)).with_volume_scaled(0.35)
        if sfx.duration > duration:
            sfx = sfx.subclipped(0, duration)
        audio_layers.append(sfx)

    subtitle_clips = []
    num_lines = len(scene["dialogues"])
    vo_cursor = 0.3

    for idx, line in enumerate(scene["dialogues"], start=1):
        vo_path = ASSETS_AUDIO_DIR / f"scene_{scene['id']}_vo_{idx}_{line['speaker']}.mp3"
        if vo_path.exists():
            vo = AudioFileClip(str(vo_path)).with_volume_scaled(1.0)
            max_vo_dur = max(0.5, duration - vo_cursor - 0.1)
            if vo.duration > max_vo_dur:
                vo = vo.subclipped(0, max_vo_dur)
            vo = vo.with_start(vo_cursor)
            audio_layers.append(vo)
            sub_dur = vo.duration
        else:
            sub_dur = (duration - 0.6) / max(1, num_lines)

        subtitle_clips.append(build_subtitle_clip(line["subtitle"], vo_cursor, sub_dur))
        vo_cursor += sub_dur + 0.25

    if audio_layers:
        video = video.with_audio(CompositeAudioClip(audio_layers))

    return CompositeVideoClip([video, *subtitle_clips], size=(TARGET_W, TARGET_H)).with_duration(duration)


def build_end_card(duration: float = 3.0) -> CompositeVideoClip:
    bg = ColorClip(size=(TARGET_W, TARGET_H), color=(0, 0, 0)).with_duration(duration)
    txt = TextClip(
        text=END_CARD_TEXT,
        font="Arial-Bold",
        font_size=60,
        color="white",
        method="caption",
        size=(TARGET_W - 160, None),
        text_align="center",
    ).with_position("center").with_duration(duration)
    return CompositeVideoClip([bg, txt], size=(TARGET_W, TARGET_H)).with_duration(duration)


def main() -> None:
    scene_clips = [assemble_scene(scene) for scene in SCENES]
    end_card = build_end_card(duration=3.0)
    final_video = concatenate_videoclips([*scene_clips, end_card], method="compose")

    out_path = OUTPUT_DIR / "ARI7_Final_9x16.mp4"
    print(f"[EXPORT] Rendering final video to {out_path}...")
    final_video.write_videofile(
        str(out_path),
        fps=30,
        codec="libx264",
        audio_codec="aac",
        threads=4,
    )
    print(f"\nDone! Final viral 9:16 video saved at: {out_path}")


if __name__ == "__main__":
    main()
