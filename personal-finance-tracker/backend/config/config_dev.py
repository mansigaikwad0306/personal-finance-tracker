import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'a_default_secret_key'
    DEBUG = False
    TESTING = False
    MYSQL_DATABASE = os.environ.get('MYSQL_DATABASE') or 'finance_tracker'
    MYSQL_USER = os.environ.get('MYSQL_USER') or 'user'
    MYSQL_PASSWORD = os.environ.get('MYSQL_PASSWORD') or 'password'
    MYSQL_HOST = os.environ.get('MYSQL_HOST') or 'db'
    REDIS_URL = os.environ.get('REDIS_URL') or 'redis://redis:6379/0'

class DevelopmentConfig(Config):
    DEBUG = True

class ProductionConfig(Config):
    DEBUG = False