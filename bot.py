import os
from dotenv import load_dotenv
from slack_bolt import App
from slack_bolt.adapter.socket_mode import SocketModeHandler

from strategies import run_limit_order, run_twap

load_dotenv()

app = App(token=os.environ["SLACK_BOT_TOKEN"])


def _handle_command(command, ack, client, strategy_fn):
    """Run a strategy and reply to the user's DM with the result."""
    ack()
    text = command.get("text", "").strip()
    user_id = command["user_id"]

    # Open a DM channel with the user and reply there
    dm = client.conversations_open(users=user_id)
    channel = dm["channel"]["id"]

    try:
        result = strategy_fn(text)
        reply = result.format_reply()
    except ValueError as e:
        reply = f":warning: Invalid arguments — {e}"
    except Exception as e:
        reply = f":x: Unexpected error — {e}"

    print(f"[bot] replying to {user_id}: {reply!r}")
    client.chat_postMessage(channel=channel, text=reply)


@app.command("/limit_order")
def handle_limit_order(command, ack, client):
    _handle_command(command, ack, client, run_limit_order)


@app.command("/twap")
def handle_twap(command, ack, client):
    _handle_command(command, ack, client, run_twap)


@app.event("message")
def handle_dm(event):
    if event.get("channel_type") == "im":
        user = event.get("user", "unknown")
        text = event.get("text", "")
        print(f"[DM] user={user} text={text!r}")


if __name__ == "__main__":
    handler = SocketModeHandler(app, os.environ["SLACK_APP_TOKEN"])
    print("Bot is running...")
    handler.start()
