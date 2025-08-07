import time
import redis
from flask import Flask

app = Flask(__name__)
# We use 'redis' as the hostname because Docker Compose will let our
# containers talk to each other using their service names.
cache = redis.Redis(host='redis', port=6379)

def get_hit_count():
    retries = 5
    while True:
        try:
            # Increment the value of a key called 'hits' in our Redis database.
            return cache.incr('hits')
        except redis.exceptions.ConnectionError as exc:
            if retries == 0:
                raise exc
            retries -= 1
            time.sleep(0.5)

# This defines the main page of our website.
@app.route('/')
def hello():
    # Every time the page is visited, we get the new count.
    count = get_hit_count()
    # Then we display it to the user.
    return 'Hello from Docker! I have been seen {} times.\n'.format(count)