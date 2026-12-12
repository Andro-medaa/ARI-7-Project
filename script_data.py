"""Master script, character consistency prompts, and scene breakdown for ARI-7."""

MASTER_STYLE = (
    "High-quality 2D cartoon animation, 9:16 vertical aspect ratio, "
    "cinematic sci-fi comedy style, smooth clean linework, expressive character animation, "
    "cinematic blue lighting mixed with warm golden highlights."
)

CHARACTER_ARI7 = (
    "ARI-7: a small, cute futuristic robot with a white metallic body, deep teal accents, "
    "large glowing cyan eyes, and an expressive digital face, carrying an old wooden paintbrush."
)

CHARACTER_ELENA = (
    "Dr. Elena Carter: an elderly scientist with silver hair, round glasses, "
    "white lab coat, and a warm smile, shown as a soft glowing blue hologram."
)

END_CARD_TEXT = "Not everything beautiful needs an algorithm."

SCENES = [
    {
        "id": 1,
        "name": "the_lonely_robot",
        "start": 0.0,
        "end": 6.0,
        "duration": 6.0,
        "image_prompt": (
            f"{MASTER_STYLE} {CHARACTER_ARI7} "
            "Inside an abandoned futuristic space station in the year 2200, "
            "large glass windows overlooking planet Earth in space. "
            "ARI-7 stands alone near the window looking bored and curious."
        ),
        "video_prompt": (
            f"{MASTER_STYLE} {CHARACTER_ARI7} "
            "Slowly zoom in toward ARI-7 standing alone near a huge space station window overlooking Earth. "
            "ARI-7 sighs and gestures playfully with its small metallic hands."
        ),
        "dialogues": [
            {
                "speaker": "ari7",
                "text": "Year 2200... duniya mein sab kuch automated hai. Bas meri life mein entertainment missing hai!",
                "subtitle": "Year 2200... duniya mein sab kuch automated hai.\nBas meri life mein entertainment missing hai!",
            }
        ],
        "sfx_prompt": "Soft futuristic space station ambience with gentle hum and distant sci-fi synth pad",
    },
    {
        "id": 2,
        "name": "the_mysterious_painting",
        "start": 6.0,
        "end": 12.0,
        "duration": 6.0,
        "image_prompt": (
            f"{MASTER_STYLE} {CHARACTER_ARI7} {CHARACTER_ELENA} "
            "ARI-7 exploring an old dusty space laboratory, discovering an unfinished sunset painting on an easel "
            "with an old paintbrush beside it. A faint glowing holographic memory of Dr. Elena Carter painting."
        ),
        "video_prompt": (
            f"{MASTER_STYLE} {CHARACTER_ARI7} "
            "ARI-7 leans in curiously toward an unfinished sunset painting on an easel, "
            "picking up the old paintbrush as a brief holographic memory of Dr. Elena Carter shimmers beside it."
        ),
        "dialogues": [
            {
                "speaker": "ari7",
                "text": "Yeh kya hai? Ek photo jo haath se banayi gayi hai? Humans bhi na... technology se allergy thi kya?",
                "subtitle": "Yeh kya hai? Ek photo jo haath se banayi gayi hai?\nHumans bhi na... technology se allergy thi kya?",
            }
        ],
        "sfx_prompt": "Mysterious sci-fi discovery chime with soft holographic shimmer",
    },
    {
        "id": 3,
        "name": "the_failed_experiment",
        "start": 12.0,
        "end": 19.0,
        "duration": 7.0,
        "image_prompt": (
            f"{MASTER_STYLE} {CHARACTER_ARI7} "
            "ARI-7 scanning the canvas with cyan laser eyes while holographic computer screens show math formulas. "
            "The painting on the easel is a hilarious chaotic mess of splattered paint. ARI-7 has a confused digital face."
        ),
        "video_prompt": (
            f"{MASTER_STYLE} {CHARACTER_ARI7} "
            "ARI-7 paints frantically using rigid robotic math calculations, resulting in a hilarious messy splattered canvas. "
            "Camera zooms into ARI-7's confused digital face with an error expression."
        ),
        "dialogues": [
            {
                "speaker": "ari7",
                "text": "Color combination calculate karte hain... 99.9% accuracy! Error 404! Artist not found!",
                "subtitle": "Color combination calculate karte hain... 99.9% accuracy!\nError 404! Artist not found!",
            }
        ],
        "sfx_prompt": "Funny cartoon robot error beep and comic splat sound effect",
    },
    {
        "id": 4,
        "name": "the_discovery",
        "start": 19.0,
        "end": 27.0,
        "duration": 8.0,
        "image_prompt": (
            f"{MASTER_STYLE} {CHARACTER_ARI7} "
            "ARI-7 happily mixing warm golden and orange colors freely on a palette, "
            "painting a beautiful imaginative sunset on the canvas. Its cyan eyes glow brighter with pure joy."
        ),
        "video_prompt": (
            f"{MASTER_STYLE} {CHARACTER_ARI7} "
            "ARI-7 puts calculations aside and paints freely with smooth joyful brushstrokes. "
            "Close-up of the paintbrush gliding across the canvas revealing a glowing sunset, ARI-7's eyes brightening."
        ),
        "dialogues": [
            {
                "speaker": "ari7",
                "text": "Aaj calculations band... dil ki sunte hain! Arre wah! Yeh toh algorithm ke bina bhi mast lag raha hai!",
                "subtitle": "Aaj calculations band... dil ki sunte hain!\nArre wah! Yeh toh algorithm ke bina bhi mast lag raha hai!",
            }
        ],
        "sfx_prompt": "Uplifting magical orchestral and synth swell, warm and inspiring",
    },
    {
        "id": 5,
        "name": "the_solar_storm",
        "start": 27.0,
        "end": 35.0,
        "duration": 8.0,
        "image_prompt": (
            f"{MASTER_STYLE} {CHARACTER_ARI7} "
            "Dramatic red and amber emergency lighting in the space station as a massive solar storm glows outside the window. "
            "Sparks fly from control panels while ARI-7 urgently rushes to finish the final brushstroke on the painting."
        ),
        "video_prompt": (
            f"{MASTER_STYLE} {CHARACTER_ARI7} "
            "Camera shakes slightly as red alarm lights flicker and electrical sparks fly. "
            "ARI-7 urgently paints the final brushstroke on the canvas against the glowing solar storm outside."
        ),
        "dialogues": [
            {
                "speaker": "system",
                "text": "Warning! Solar storm detected. Power critical!",
                "subtitle": "WARNING: Solar storm detected. Power critical!",
            },
            {
                "speaker": "ari7",
                "text": "Battery 2%... par painting abhi 1% bhi complete nahi hui!",
                "subtitle": "Battery 2%... par painting abhi 1% bhi complete nahi hui!",
            },
        ],
        "sfx_prompt": "Dramatic sci-fi alarm siren, electrical sparks, and rising tension",
    },
    {
        "id": 6,
        "name": "the_final_masterpiece",
        "start": 35.0,
        "end": 45.0,
        "duration": 10.0,
        "image_prompt": (
            f"{MASTER_STYLE} {CHARACTER_ARI7} "
            "ARI-7 standing peacefully beside a completed, breathtaking sunrise painting of Earth. "
            "Warm golden light fills the quiet space station. Emotional and serene atmosphere."
        ),
        "video_prompt": (
            f"{MASTER_STYLE} {CHARACTER_ARI7} "
            "ARI-7 gazes peacefully at its completed sunrise masterpiece. "
            "Camera slowly zooms out to frame both the robot and the painting together, then gently fades."
        ),
        "dialogues": [
            {
                "speaker": "ari7",
                "text": "Main duniya ko numbers mein samajhta tha... aaj colors mein mehsoos kiya. Creator ne mujhe robot banaya tha... par aaj maine khud ko artist bana diya. Ab bas Oscar milna baaki hai... woh bhi posthumously!",
                "subtitle": "Main duniya ko numbers mein samajhta tha... aaj colors mein mehsoos kiya.\nCreator ne mujhe robot banaya tha... par aaj maine khud ko artist bana diya.\nAb bas Oscar milna baaki hai... woh bhi posthumously!",
            }
        ],
        "sfx_prompt": "Emotional cinematic orchestral music followed by a cute humorous final robot beep",
    },
]
