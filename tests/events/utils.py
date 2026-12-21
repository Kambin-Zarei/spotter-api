from datetime import date, datetime

from sqlalchemy import inspect


def serialize(instance, exclude=None):
    exc = set(exclude or [])
    exc.update(["id", "geo", "created_at"])
    mapper = inspect(instance).mapper
    result = {}

    for col in mapper.column_attrs:
        k = col.key
        if k in exc:
            continue

        v = getattr(instance, k)

        if isinstance(v, (datetime, date)):
            v = v.isoformat()

        result[k] = v

    return result
