import os

from dotenv import load_dotenv

load_dotenv()


# Slack
SLACK_BOT_TOKEN = os.getenv("SLACK_BOT_TOKEN")
SLACK_APP_TOKEN = os.getenv("SLACK_APP_TOKEN")


# Replicate
REPLICATE_API_TOKEN = os.getenv("REPLICATE_API_TOKEN")
REPLICATE_MODEL = os.getenv("REPLICATE_MODEL")
REPLICATE_MODEL_VERSION = os.getenv("REPLICATE_MODEL_VERSION")


# LoRA
LORA_TRIGGER_WORD = os.getenv("LORA_TRIGGER_WORD")


# Validate required configuration
required_variables = {
    "SLACK_BOT_TOKEN": SLACK_BOT_TOKEN,
    "SLACK_APP_TOKEN": SLACK_APP_TOKEN,
    "REPLICATE_API_TOKEN": REPLICATE_API_TOKEN,
    "REPLICATE_MODEL": REPLICATE_MODEL,
    "REPLICATE_MODEL_VERSION": REPLICATE_MODEL_VERSION,
    "LORA_TRIGGER_WORD": LORA_TRIGGER_WORD,
}

missing_variables = [
    name for name, value in required_variables.items()
    if not value
]

if missing_variables:
    raise ValueError(
        "Missing environment variables: "
        + ", ".join(missing_variables)
    )
