import logging
import os
import re
import threading
import time
import urllib.error
import urllib.request

from dotenv import load_dotenv
from flask import Flask, request
from slack_bolt import App
from slack_bolt.adapter.flask import SlackRequestHandler

load_dotenv()
logging.basicConfig(level=logging.INFO)

slack_bot_token = os.environ["SLACK_BOT_TOKEN"]
slack_signing_secret = os.environ["SLACK_SIGNING_SECRET"]
uppies_push_url = os.getenv("UPPIES_PUSH_URL")

app = App(
    token=slack_bot_token,
    signing_secret=slack_signing_secret,
)

@app.message(re.compile(r'singapore', re.IGNORECASE))
def singapore(event, say, logger):
    logger.info(f'oooo theres a event -> {event}')

    # reply in the thread if the message was in one, otherwise in the channel
    say(text='kaihang dont', thread_ts=event.get('thread_ts'))

@app.event("message")
def ignore_other_messages():
    pass

def push_monitor(push_url):
    # ping the uptime monitor only while slack accepts our token.
    # this doesn't prove slack can reach our request url
    while True:
        try:
            app.client.auth_test()
            req = urllib.request.Request(push_url, headers={"User-Agent": "push-monitor"})
            with urllib.request.urlopen(req, timeout=10) as response:
                response.read()
        except urllib.error.HTTPError as e:
            # the url has a secret token in it, never log the url or the message
            try:
                body = e.read().decode(errors="replace")[:200]
            except Exception:
                body = ""
            app.logger.warning(f"push monitor got HTTP {e.code} {e.reason} body={body}")
        except Exception as e:
            # the url has a secret token in it, never log the url or the message
            app.logger.warning(f"push monitor failed: {type(e).__name__}")
        time.sleep(60)

flask_app = Flask(__name__)
handler = SlackRequestHandler(app)

@flask_app.route("/slack/dont/events", methods=["POST"])
def slack_events():
    return handler.handle(request)

if uppies_push_url:
    threading.Thread(target=push_monitor, args=(uppies_push_url,), daemon=True).start()


if __name__ == "__main__":
    flask_app.run(port=3000)  # local testing only
