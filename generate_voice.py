import asyncio
import os
import edge_tts

# ==========================================================
# CONFIG
# ==========================================================

VOICE = "en-US-AriaNeural"
RATE = "-5%"
PITCH = "+0Hz"

OUTPUT_DIR = "voice"


# ==========================================================
# VOICE SCRIPTS (MERGED BY SCENE)
# ==========================================================

texts = {
    # ------------------------------------------------------
    # SECTION 3.1: Pre-training Formulation (Region-Text Pairs)
    # ------------------------------------------------------
    "3_1": """
Traditional object detectors rely on instance annotations, pairing bounding boxes with fixed category labels.
This fixed vocabulary limits detection to predefined classes, failing when encountering unknown objects like a kite.
YOLO-World reformulates detection by replacing discrete category labels C sub i with open language representations T sub i.
Here, text can take three forms: category names, noun phrases, or detailed descriptions.
Instead of rigid class predictions, the same visual region can now map flexibly to diverse text prompts.
So, how does visual information seamlessly interact with language features? Let's explore this in the following section.
""",

    # ------------------------------------------------------
    # SECTION 3.2: Network Architecture & RepVL-PAN
    # ------------------------------------------------------
    "3_2": """
To bridge vision and language, YOLO-World adopts a dual-stream architecture processing image and text inputs in parallel.
In the text stream, user prompts or category descriptions are passed through the CLIP Text Encoder to generate Text Embeddings.
Simultaneously, the input image goes through the YOLO backbone to extract multi-scale visual features C3, C4, and C5.
These two feature streams then converge at the RepVL-PAN for multi-modal interaction and fusion.
The output of RepVL-PAN passes to the Detection Head to predict Bounding Boxes and produce corresponding Object Embeddings.
The similarity between a visual region and a textual concept is computed as the dot product of their L2-normalized embeddings, combined with learnable scale alpha and shift beta factors.
As a result, the model identifies which visual region accurately matches each language concept based on the highest similarity score.
So, what exactly happens inside the RepVL-PAN to fuse these two streams of information? Let's find out in the next section.
""",

    # ------------------------------------------------------
    # SECTION 3.3: Two-Way Fusion & Re-parameterization
    # ------------------------------------------------------
    "3_3": """
RepVL-PAN serves as a dual-path bridge between vision and language, built on two core components: Text-guided CSPLayer and Image-Pooling Attention.
First is the text-to-visual guidance path.CSPLayer takes multi-scale image features and integrates them with text embeddings.
For each image feature, the model calculates similarity scores across the entire vocabulary, applying a sigmoid function to generate a spatial attention map.
Following Equation 2, this attention map directly scales the image features, producing visual representations rich in language semantics.
As a result, terms like "dog" precisely activate their corresponding visual regions within the image.
In the reverse direction, the model leverages Image-Pooling Attention to inject visual context back into the text representation.
Max pooling is applied over 3x3 regions across multi-scale features, aggregating them into exactly 27 visual patch tokens.
Following Equation 3, these patch tokens pass through Multi-Head Attention to update text embeddings into vision-aware features.
This bidirectional interaction ensures images guide text while text informs images, fully optimizing the feature fusion process.
Crucially during inference, the offline vocabulary embeddings are re-parameterized directly into the weights of Conv or Linear layers.
This allows us to completely bypass the Text Encoder at deployment, eliminating the overhead of re-encoding text for every frame.
This is the key to how YOLO-World achieves real-time open-vocabulary detection and ultra-efficient edge deployment.

So how does YOLO-World learn such strong vision-language associations in the first place? The answer lies in Region-Text Contrastive Learning.
""",
}


# ==========================================================
# GENERATE VOICE
# ==========================================================

async def generate_voice(text, output_path):
    communicate = edge_tts.Communicate(
        text=text.strip(),
        voice=VOICE,
        rate=RATE,
        pitch=PITCH,
    )
    await communicate.save(output_path)


# ==========================================================
# MAIN
# ==========================================================

async def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    print()
    print("=" * 65)
    print("YOLO-WORLD VOICE GENERATOR (SCENE-BASED)")
    print("=" * 65)
    print(f"Voice : {VOICE}")
    print(f"Rate  : {RATE}")
    print(f"Pitch : {PITCH}")
    print(f"Files : {len(texts)}")
    print("=" * 65)
    print()

    for index, (name, text) in enumerate(texts.items(), start=1):
        output_path = os.path.join(OUTPUT_DIR, f"{name}.mp3")

        print(f"[{index:02d}/{len(texts):02d}] {name}.mp3")

        try:
            await generate_voice(text, output_path)

            if os.path.exists(output_path):
                size = os.path.getsize(output_path)
                print(f"       ✓ Generated ({size:,} bytes)")
            else:
                print("       ✗ File was not created")

        except Exception as e:
            print(f"       ✗ ERROR: {type(e).__name__}: {e}")

    print()
    print("=" * 65)
    print("VOICE GENERATION COMPLETED")
    print("=" * 65)
    print(f"Output: {os.path.abspath(OUTPUT_DIR)}")
    print()


# ==========================================================
# ENTRY POINT
# ==========================================================

if __name__ == "__main__":
    asyncio.run(main())