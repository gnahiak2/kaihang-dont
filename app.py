import os
import re
import threading
import time
import urllib.error
import urllib.request
import dotenv

from slack_bolt import App
from slack_bolt.adapter.socket_mode import SocketModeHandler
from slack_bolt.context import say
from slack_sdk.errors import SlackApiError

from dotenv import load_dotenv

load_dotenv()

slack_app_token = os.getenv("SLACK_APP_TOKEN")
slack_bot_token = os.getenv("SLACK_BOT_TOKEN")
slack_signing_secret = os.getenv("SLACK_SIGNING_SECRET")
uppies_push_url = os.getenv("UPPIES_PUSH_URL")

app = App(
    token = slack_bot_token,
    signing_secret = slack_signing_secret
)

@app.message(re.compile(r'singapore', re.IGNORECASE))
def singapore(event, say, logger):
    logger.info(f'oooo theres a event -> {event}')

    # reply in the thread if the message was in one, otherwise in the channel
    say(text='kaihang dont', thread_ts=event.get('thread_ts'))

def push_monitor(client, push_url):
    # ping the uptime monitor only while slack is connected, so a hung
    # socket connection shows up as down instead of looking healthy
    while True:
        try:
            if client.is_connected():
                request = urllib.request.Request(push_url, headers={"User-Agent": "push-monitor"})
                with urllib.request.urlopen(request, timeout=10) as response:
                    response.read()
                time.sleep(60)
            else:
                time.sleep(5)
        except urllib.error.HTTPError as e:
            # the url has a secret token in it, never log the url or the message
            try:
                body = e.read().decode(errors="replace")[:200]
            except Exception:
                body = ""
            app.logger.warning(f"push monitor got HTTP {e.code} {e.reason} body={body}")
            time.sleep(60)
        except Exception as e:
            # the url has a secret token in it, never log the url or the message
            app.logger.warning(f"push monitor failed: {type(e).__name__}")
            time.sleep(60)

if __name__ == "__main__":
    handler = SocketModeHandler(app, os.environ["SLACK_APP_TOKEN"])

    if uppies_push_url:
        threading.Thread(target=push_monitor, args=(handler.client, uppies_push_url), daemon=True).start()

    handler.start()
