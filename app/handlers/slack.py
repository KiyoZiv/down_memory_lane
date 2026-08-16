from app.services.prompt_builder import build_prompt
from app.services.image_generator import generate_image
from app.services.slack_service import (
    send_thread_reply,
    upload_image,
)


def register_handlers(app):

    @app.event("app_mention")
    def handle_mention(event, say, client):

        thread_ts = event["ts"]
        channel_id = event["channel"]

        raw_text = event.get("text", "")

        # Remove the bot mention from the message.
        user_prompt = raw_text.split(">", 1)[-1].strip()

        if not user_prompt:
            send_thread_reply(
                say,
                thread_ts,
                (
                    "👋 Tell me what childhood memory you'd like "
                    "me to create.\n\n"
                    "For example:\n"
                    "• `5-year-old me on a beach`\n"
                    "• `10-year-old me in my classroom`\n"
                    "• `2-year-old me in my backyard`"
                ),
            )
            return

        try:

            # Build the model prompt.
            generation_prompt = build_prompt(user_prompt)

            # Tell the user generation has started.
            send_thread_reply(
                say,
                thread_ts,
                (
                    "🎨 Creating your childhood memory...\n\n"
                    f"_{user_prompt}_"
                ),
            )

            # Generate the image.
            image_bytes = generate_image(generation_prompt)

            # Upload image to the same thread.
            upload_image(
                client=client,
                channel_id=channel_id,
                thread_ts=thread_ts,
                image_bytes=image_bytes,
            )

        except ValueError as error:

            send_thread_reply(
                say,
                thread_ts,
                f"⚠️ {error}",

            )

        except Exception as error:

            print(f"❌ Unexpected error: {error}")

            send_thread_reply(
                say,
                thread_ts,
                (
                    "⚠️ I couldn't generate that memory right now. "
                    "Please try again."
                ),
            )
