# kaihang dont
whenever someone says singapore in a thread/channel that the bot is in, it replies kaihang dont


here's an AWESOME screenshot of my project :3 


![awesome screenshot](https://coral.hackclub.com/rails/active_storage/blobs/proxy/eyJfcmFpbHMiOnsiZGF0YSI6MTUyNiwicHVyIjoiYmxvYl9pZCJ9fQ==--973be16cd3778f84c5db4c53572f0540f75b28ad/Screenshot%20From%202026-11-18%2015-48-49.png)

## demo
any channel with the bot added works but heres a [video :3](https://drive.google.com/file/d/1-cgBUC4QZuvmagGk0arL4KSuGogJNHYN/view?usp=sharing)

## HOW THIS WAS MADE
this project was made in [Python](https://www.python.org/) with the [Slack Bolt for Python SDK](https://docs.slack.dev/tools/bolt-python/)

## heres how to run the project :)
1. Clone the source code to your device
```sh
git clone https://github.com/gnahiak2/kaihang-dont.git
cd kaihang-dont
```

2. Install the project's dependencies
```sh
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

3. Fill in the .env
```sh
cp .env.example .env
```
you need SLACK_APP_TOKEN, SLACK_BOT_TOKEN, and SLACK_SIGNING_SECRET. UPPIES_PUSH_URL is optional.

4. Run it 
```sh
python3 app.py
```
and be joyous!

## alternative (docker)
1. Fill in the .env
```sh
cp .env.example .env
```

2. Run it
```sh
docker compose up -d
```


## AI DISCLOSURE
AI was used for debugging and stuff
