import os
from dotenv import load_dotenv
from slack_bolt import App

load_dotenv()
from slack_bolt.adapter.socket_mode import SocketModeHandler

app = App(token=os.environ["SLACK_BOT_TOKEN"])

@app.event("message")
def handle_message(event, say):
    # Only handle DMs (channel type "im")
    if event.get("channel_type") == "im":
        user = event.get("user", "unknown")
        text = event.get("text", "")
        print(f"[DM] user={user} text={text!r}")

if __name__ == "__main__":
    handler = SocketModeHandler(app, os.environ["SLACK_APP_TOKEN"])
    handler.start()
