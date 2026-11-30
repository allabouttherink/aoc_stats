'''App initializaton'''
import logging
import datetime

from flask import Flask
from flask_bootstrap import Bootstrap
from flask_moment import Moment
from flask_apscheduler import APScheduler

from config import Config

# init logging
logger = logging.getLogger('aoc_stats')
logger.setLevel(logging.DEBUG)
gunicorn_error_logger = logging.getLogger('gunicorn.error')
logger.handlers.extend(gunicorn_error_logger.handlers)

# init flask app
app = Flask(__name__)
app.config.from_object(Config)
bootstrap = Bootstrap(app)
moment = Moment(app)
scheduler = APScheduler()
scheduler.start()

# init AOC
from . import aoc

app.aoc_cache = {}

def get_default_year(now=None):
    '''Default to the year of the most recent Dec 1 (UTC).'''
    now = now or datetime.datetime.utcnow()
    dec1 = datetime.datetime(now.year, 12, 1)
    return now.year if now >= dec1 else now.year - 1

def get_aoc(year=None):
    '''Get (or create) cached AOC object for a specific year.'''
    default_year = get_default_year()
    y = int(year or default_year)
    if y not in app.aoc_cache:
        app.aoc_cache[y] = aoc.AOC(app, year=y)
    return app.aoc_cache[y]

app.get_default_year = get_default_year
app.get_aoc = get_aoc
app.aoc = app.get_aoc()
from . import routes

# update data every 15 minutes
@scheduler.task('interval', id='data_update', seconds=900)
def data_update():
    for year_aoc in app.aoc_cache.values():
        if year_aoc.do_update:
            year_aoc.update()
