from redis import Redis
from flask import current_app

class Cache:
    def __init__(self):
        self.redis = Redis(host=current_app.config['REDIS_HOST'], port=current_app.config['REDIS_PORT'])

    def set(self, key, value, timeout=None):
        self.redis.set(key, value, ex=timeout)

    def get(self, key):
        return self.redis.get(key)

    def delete(self, key):
        self.redis.delete(key)

    def exists(self, key):
        return self.redis.exists(key)