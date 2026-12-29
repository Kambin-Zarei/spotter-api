from tests.events.schemas import ResponseSchema


def assert_event_response(res, status):
    assert res.status_code == status
    problems = ResponseSchema(many=isinstance(res.json, list)).validate(res.json)
    assert not problems, problems
