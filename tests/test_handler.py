from tests.utils import assert_error_response


def test_unknown_url(client):
    for unknown_url in ["/api/v1/unknown", "/api/v1/events/abc"]:
        res = client.get(unknown_url)
        assert_error_response(res, 404)


def test_invalid_method(client):
    res = client.post("/api/v1/events")
    assert_error_response(res, 405)
