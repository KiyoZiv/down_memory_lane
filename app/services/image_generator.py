import replicate

from app.config import (
    REPLICATE_MODEL,
    REPLICATE_MODEL_VERSION,
)


MODEL_ID = f"{REPLICATE_MODEL}:{REPLICATE_MODEL_VERSION}"


def generate_image(prompt: str) -> bytes:
    """
    Generate an image using our trained Flux LoRA on Replicate.

    Returns:
        bytes: Generated image data.
    """

    print("🎨 Sending image generation request to Replicate...")
    print(f"Model: {MODEL_ID}")
    print(f"Prompt: {prompt}")

    output = replicate.run(
        MODEL_ID,
        input={
            "prompt": prompt,
        },
    )

    # Our model returns image FileOutput objects.
    image = output[0]

    image_bytes = image.read()

    print("✅ Image generation completed.")

    return image_bytes
