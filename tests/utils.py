from app.schemas import ErrorSchema


def assert_error_response(res, status):
    diff = ErrorSchema().validate(res.json)
    assert not diff, (status, res.json)
    assert res.status_code == status, (status, res.json)
    assert res.json["code"] == status, (status, res.json)
