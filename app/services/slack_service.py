def send_thread_reply(say, thread_ts: str, text: str):
    """
    Send a text reply inside the original Slack thread.
    """

    say(
        text=text,
        thread_ts=thread_ts,
    )


def upload_image(
    client,
    channel_id: str,
    thread_ts: str,
    image_bytes: bytes,
):
    """
    Upload the generated image to the original Slack thread.
    """

    return client.files_upload_v2(
        channel=channel_id,
        thread_ts=thread_ts,
        file=image_bytes,
        filename="childhood_memory.png",
        title="Down Memory Lane",
        initial_comment=(
            "🖼️ Here's your childhood memory!"
        ),
    )
