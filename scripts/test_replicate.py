import replicate

from app.config import (
    REPLICATE_MODEL,
    REPLICATE_MODEL_VERSION,
    LORA_TRIGGER_WORD,
)


MODEL_ID = f"{REPLICATE_MODEL}:{REPLICATE_MODEL_VERSION}"


prompt = (
    f"{LORA_TRIGGER_WORD}, "
    "5-year-old me playing football in my backyard, "
    "realistic childhood photograph, "
    "natural lighting, candid composition, "
    "authentic family photograph"
)


print("🚀 Sending request to Replicate...")
print(f"Model: {MODEL_ID}")
print(f"Prompt: {prompt}")


output = replicate.run(
    MODEL_ID,
    input={
        "prompt": prompt,
    },
)


print("✅ Generation completed!")

# Replicate image models commonly return a list of FileOutput objects.
image = output[0]

with open("test_output.png", "wb") as file:
    file.write(image.read())


print("🖼️ Image saved to test_output.png")
