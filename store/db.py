import os
from mongoengine import connect

_connection = None


def init_connection():
    global _connection
    if _connection:
        return _connection
    uri = os.getenv('MONGO_URI', 'mongodb://localhost:27017')
    name = os.getenv('MONGO_DB', 'ecomdb')
    _connection = connect(db=name, host=uri)
    return _connection
