from database.models import Request, db


def db_update(request_type, result, user_id):
    with db:
        Request.create(request_type=request_type, result=result, user_id=user_id)


def db_get(user_id):

    return [
        [i.id, [i.request_type, i.result]]
        for i in Request.select().where(Request.user_id == user_id)
    ]


db.connect()
db.create_tables([Request])
