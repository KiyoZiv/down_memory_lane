# Down Memory Lane

An AI-powered Slack bot that generates realistic childhood memories from natural-language prompts.

Users can describe a childhood scene directly in Slack, and the bot uses a custom-trained Flux LoRA model through Replicate to generate an image and return it to the same Slack thread.

## Demo

Example Slack request:

> @Down Memory Lane Bot 5-year-old me playing football in my backyard

The bot:

1. Receives the Slack mention.
2. Extracts the user's image description.
3. Builds a prompt for the image-generation model.
4. Sends the prompt to the custom Flux LoRA model on Replicate.
5. Receives the generated image.
6. Uploads the image back into the original Slack thread.

## Architecture

```text
                    Slack
                      │
                      │ @mention
                      ▼
              ┌───────────────┐
              │  Slack Bolt   │
              │  Socket Mode  │
              └───────┬───────┘
                      │
                      ▼
              ┌───────────────┐
              │ Slack Handler │
              │               │
              │ Extract prompt│
              └───────┬───────┘
                      │
                      ▼
              ┌───────────────┐
              │ Prompt Builder│
              │               │
              │ Add LoRA      │
              │ trigger word  │
              └───────┬───────┘
                      │
                      ▼
              ┌───────────────┐
              │   Replicate   │
              │               │
              │ Custom Flux   │
              │     LoRA      │
              └───────┬───────┘
                      │
                      ▼
                Generated Image
                      │
                      ▼
              ┌───────────────┐
              │ Slack Service │
              │               │
              │ Upload image  │
              │ to thread     │
              └───────┬───────┘
                      │
                      ▼
                    Slack
```

## Tech Stack

* **Python** — application logic
* **Slack Bolt** — Slack bot framework
* **Slack Socket Mode** — real-time communication between Slack and the application
* **Replicate** — model inference
* **Flux LoRA** — personalized image generation
* **python-dotenv** — environment configuration

## Project Structure

```text
down_memory_lane/
│
├── app/
│   ├── handlers/
│   │   └── slack.py
│   │
│   ├── services/
│   │   ├── image_generator.py
│   │   ├── prompt_builder.py
│   │   └── slack_service.py
│   │
│   ├── config.py
│   └── main.py
│
├── assets/
│   └── training/
│
├── scripts/
│   └── test_replicate.py
│
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## How It Works

### 1. Slack request

The user mentions the bot in a Slack channel with a description of the desired childhood scene.

```text
@Down Memory Lane Bot 5-year-old me on a beach
```

### 2. Prompt extraction

The Slack handler removes the bot mention and extracts the user's actual request.

```text
5-year-old me on a beach
```

### 3. Prompt building

The prompt builder adds the trained LoRA's trigger word and generation instructions.

For example:

```text
VDMTOK, 5-year-old me on a beach,
realistic childhood photograph,
natural lighting,
authentic family photography,
candid composition...
```

### 4. Image generation

The generated prompt is sent to the custom Flux LoRA hosted on Replicate.

The LoRA was trained using a personal image dataset so that the model can generate images representing the trained subject in different scenes.

### 5. Slack response

The generated image is uploaded back to the original Slack thread.

This keeps the entire interaction together in one conversation.

## Environment Variables

Create a `.env` file containing:

```env
SLACK_BOT_TOKEN=
SLACK_APP_TOKEN=

REPLICATE_API_TOKEN=

REPLICATE_MODEL=
REPLICATE_MODEL_VERSION=

LORA_TRIGGER_WORD=
```

Never commit `.env` or API tokens to GitHub.

Use `.env.example` as the template for configuring a new environment.

## Running Locally

### 1. Clone the repository

```bash
git clone https://github.com/KiyoZiv/down_memory_lane.git
cd down_memory_lane
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the environment

Windows:

```powershell
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure environment variables

Create `.env` and provide the required Slack and Replicate credentials.

### 6. Start the bot

```bash
python -m app.main
```

The application should start the Slack Socket Mode connection.

## Example

In Slack:

```text
@Down Memory Lane Bot 10-year-old me sitting in my classroom
```

The bot processes the request and returns the generated childhood image in the same Slack thread.

## Error Handling

The application handles several basic failure cases:

* Empty image descriptions
* Invalid or missing configuration
* Image-generation failures
* Unexpected application errors

For an empty request, the bot asks the user to provide a description instead of sending an unnecessary generation request.

## Security

The following are intentionally excluded from the repository:

* Slack bot tokens
* Slack app tokens
* Replicate API tokens
* Personal training images
* Generated personal images

These are kept locally through environment variables and `.gitignore`.

## Future Improvements

Potential improvements include:

* More advanced prompt interpretation
* Better control over requested age
* Additional generation parameters
* Generation progress updates
* Persistent generation history
* Multiple LoRA/model profiles
* Improved image moderation and validation
* Cloud deployment for continuous availability

## Assignment Context

This project was developed as a prototype for an AI-powered Slack experience where users can generate imaginative childhood photos from text descriptions.

The implementation demonstrates the complete flow from Slack interaction through personalized Flux LoRA image generation and back to the Slack conversation.
