import asyncio
import edge_tts
import os

VOICE = "en-US-AriaNeural"

texts = {

    # ==========================================================
    # SCENE 1 — INTRO
    # ==========================================================

    "01_intro": """
Before looking at YOLO-World, let's first understand the basic idea behind object detection.

Given an image, an object detector answers two questions:
where is the object, and what is the object?
""",

    # ==========================================================
    # SCENE 2 — TRADITIONAL YOLO
    # ==========================================================

    "02_yolo": """
Traditional YOLO performs detection by predicting bounding boxes together with object classes.

But these classes come from a predefined vocabulary.
""",

    # ==========================================================
    # SCENE 3 — FIXED VOCABULARY
    # ==========================================================

    "03_fixed_vocab": """
For example, if YOLO has been trained to recognize dogs, cats, cars, and people,
these are the concepts it knows how to detect.

But what happens if we ask it to detect something outside this vocabulary,
such as a kite?

The detector simply does not have that class available.
""",

    # ==========================================================
    # SCENE 4 — OPEN VOCABULARY
    # ==========================================================

    "04_open_vocab": """
So what if we could tell the detector what we want to find using language?

Instead of fixing the classes in advance,
we provide a text prompt, such as kite or backpack.

The detector can then use this prompt to search for the corresponding objects in the image.

This is the idea behind open-vocabulary object detection.
""",

    # ==========================================================
    # SCENE 5 — COMPARISON + YOLO-WORLD
    # ==========================================================

    "05_yoloworld": """
This leads to an important comparison.

Traditional detectors rely on a fixed vocabulary,
while open-vocabulary approaches allow the detector to work with more flexible categories.

YOLO-World brings this idea directly into the YOLO framework.

Instead of relying only on predefined classes,
it allows visual objects to be associated with language concepts.
""",

    # ==========================================================
    # SCENE 6 — OVERALL ARCHITECTURE
    # ==========================================================

    "06_architecture": """
But this raises an important question.

How can an image region know which text corresponds to it?

At a high level, YOLO-World processes visual information from the image
and language information from a text prompt.

These two representations are then connected,
allowing image regions to be associated with their corresponding language concepts.

In the next part, we'll take a closer look at how this connection is built.
"""
}


async def generate_voice(name, text):

    os.makedirs("voice", exist_ok=True)

    output = f"voice/{name}.mp3"

    communicate = edge_tts.Communicate(
        text=text,
        voice=VOICE,
        rate="-5%",
        pitch="+0Hz"
    )

    await communicate.save(output)

    print(f"Created: {output}")


async def main():

    for name, text in texts.items():
        await generate_voice(name, text)


asyncio.run(main())