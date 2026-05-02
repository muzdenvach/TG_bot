from peewee import *


db = SqliteDatabase("database/data.db")


class Request(Model):
    id = PrimaryKeyField(unique=True)
    user_id = TextField()
    request_type = TextField()
    result = TextField()

    class Meta:
        database = db


