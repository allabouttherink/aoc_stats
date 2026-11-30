'''App config'''
import os

from dotenv import load_dotenv

# load local .env values (if present)
load_dotenv()

# AOC leaderboard URL pieces
AOC_LEADERBOARD_ID=""
AOC_URL_TEMPLATE="https://adventofcode.com/{year}/leaderboard/private/view/{leaderboard_id}.json"

# AOC session key - pull from cookie
AOC_SESSION=""

# user agent string sent in all requests
AOC_USER_AGENT="github.com/allabouttherink/aoc_stats by allabouttherink@protonmail.com"

class Config(object):
    '''Read config from environment or use defaults'''

    # AOC connection info
    AOC_LEADERBOARD_ID = os.environ.get('AOC_LEADERBOARD_ID') or AOC_LEADERBOARD_ID
    AOC_URL_TEMPLATE = os.environ.get('AOC_URL_TEMPLATE') or AOC_URL_TEMPLATE
    AOC_URL = os.environ.get('AOC_URL') or ""
    SESSION_KEY = os.environ.get('AOC_SESSION') or AOC_SESSION
    USER_AGENT = os.environ.get('AOC_USER_AGENT') or AOC_USER_AGENT

    # data file
    BASEDIR = os.path.abspath(os.path.dirname(__file__))
    CACHE_DIR = os.path.join(BASEDIR, 'data')
    CACHE_FILE_TEMPLATE = os.path.join(CACHE_DIR, '{year}.json')

    # set to False for testing - will not update data and just read from cache
    DATA_UPDATE = True
    #DATA_UPDATE = False
