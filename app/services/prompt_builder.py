from app.config import LORA_TRIGGER_WORD


def build_prompt(user_prompt: str) -> str:
    """
    Convert the user's Slack request into a prompt
    suitable for the trained Flux LoRA.
    """

    user_prompt = user_prompt.strip()

    if not user_prompt:
        raise ValueError(
            "Please describe the childhood scene you'd like me to generate."
        )

    return (
        f"{LORA_TRIGGER_WORD}, "
        f"{user_prompt}, "
        "realistic childhood photograph, "
        "authentic family photography, "
        "natural lighting, "
        "candid composition, "
        "natural facial expression, "
        "realistic skin and hair details, "
        "photorealistic"
    )
