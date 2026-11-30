# AOC Stats
Private leaderboard data visualizer for AdventOfCode

## Setup environment
From the top of the repo do the following:
* Initialize python virtual environment: `python3 -m venv .venv`
* Activate venv: `source .venv/bin/activate`
* Setup venv: `pip3 install -r requirements.txt`

## Configure
Do not hardcode secrets in `config.py`.

Use environment variables in one of these ways:

1) Create a local `.env` file (recommended)
* Copy `.env.example` to `.env`
* Fill in values for `AOC_LEADERBOARD_ID` and `AOC_SESSION`
* `.env` is loaded automatically by `python-dotenv`

2) Export in your shell session
* `export AOC_LEADERBOARD_ID=1234567`
* `export AOC_SESSION=...`

Default URL is generated automatically as:
`https://adventofcode.com/{year}/leaderboard/private/view/{AOC_LEADERBOARD_ID}.json`

Optional overrides:
* `AOC_URL` (direct full URL; fixed unless it uses `{year}` and `{leaderboard_id}` placeholders)
* `AOC_USER_AGENT`

### Dynamic year switching
The app supports switching years in the UI. It will fetch and cache each selected year
separately under `data/<year>.json`.

If no `year` is selected, the app defaults to the year of the most recent Dec 1 (UTC).

Legacy `data/latest.json` is no longer used.

You can also provide `AOC_URL_TEMPLATE` if you need a custom URL pattern.

## Run
Run locally with `bin/aoc_stats`. Access `localhost:8000` in your browser.
