from slack_bolt import App
from slack_bolt.adapter.socket_mode import SocketModeHandler

from app.config import SLACK_APP_TOKEN, SLACK_BOT_TOKEN
from app.handlers.slack import register_handlers


app = App(token=SLACK_BOT_TOKEN)

register_handlers(app)


if __name__ == "__main__":
    print("🚀 Down Memory Lane bot is starting...")

    handler = SocketModeHandler(app, SLACK_APP_TOKEN)
    handler.start()
