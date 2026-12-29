from tests.events.utils import assert_event_response
from tests.utils import assert_error_response


def test_valid_id(client, seed_single):
    res = client.get(f"/api/v1/events/{seed_single['id']}")
    assert_event_response(res, 200)
    assert res.json == seed_single


def test_invalid_id(client, seed_single):
    res = client.get(f"/api/v1/events/{seed_single['id'] + 1}")
    assert_error_response(res, 404)
