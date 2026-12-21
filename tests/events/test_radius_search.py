from datetime import UTC, datetime

from geoalchemy2.shape import to_shape

from tests.events.utils import serialize


def test_partial_request(client):
    res = client.get("/api/v1/events?lon=&lat=90&radius_m=")
    assert res.status_code == 400

    res = client.get("/api/v1/events?lon=-180&lat=&radius_m=")
    assert res.status_code == 400

    res = client.get("/api/v1/events?lon=-&lat=&radius_m=5000")
    assert res.status_code == 400


def test_bounds(client):
    lon_bounds = [-180, 180]
    lat_bounds = [-90, 90]
    radius_bounds_m = [0, 5000]

    # Longitude
    res = client.get(
        f"/api/v1/events?lon={lon_bounds[0] - 0.1}&lat={lat_bounds[0]}&radius_m={radius_bounds_m[0]}"
    )
    assert res.status_code == 400
    res = client.get(
        f"/api/v1/events?lon={lon_bounds[1] + 0.1}&lat={lat_bounds[0]}&radius_m={radius_bounds_m[0]}"
    )
    assert res.status_code == 400

    # Latitude
    res = client.get(
        f"/api/v1/events?lon={lon_bounds[0]}&lat={lat_bounds[0] - 0.1}&radius_m={radius_bounds_m[0]}"
    )
    assert res.status_code == 400
    res = client.get(
        f"/api/v1/events?lon={lon_bounds[1]}&lat={lat_bounds[1] + 0.1}&radius_m={radius_bounds_m[0]}"
    )
    assert res.status_code == 400

    # Radius
    res = client.get(
        f"/api/v1/events?lon={lon_bounds[0]}&lat={lat_bounds[0]}&radius_m={radius_bounds_m[0] - 0.1}"
    )
    assert res.status_code == 400
    res = client.get(
        f"/api/v1/events?lon={lon_bounds[1]}&lat={lat_bounds[1]}&radius_m={radius_bounds_m[1] + 0.1}"
    )
    assert res.status_code == 400


def test_single_event_within_max_radius(client, seed_list):
    lon = -79.955775
    lat = 40.398214293496
    radius_m = 5000

    res = client.get(f"/api/v1/events?lon={lon}&lat={lat}&radius_m={radius_m}")
    assert res.status_code == 200
    assert isinstance(res.json, list)
    assert len(res.json) == 1
    query_match = res.json[0]
    assert query_match == serialize(seed_list[0])


def test_no_event_within_max_radius(client, seed_list):
    lon = -79.955775
    lat = 40.39819
    radius_m = 5000
    res = client.get(f"/api/v1/events?lon={lon}&lat={lat}&radius_m={radius_m}")
    assert res.status_code == 200
    assert isinstance(res.json, list)
    assert not res.json


def test_event_as_radius_center(client, seed_list):
    point = to_shape(seed_list[0].geo)
    lon = point.x
    lat = point.y
    radius_m = 0
    res = client.get(f"/api/v1/events?lon={lon}&lat={lat}&radius_m={radius_m}")
    assert res.status_code == 200
    assert isinstance(res.json, list)
    assert len(res.json) == 1
    query_match = res.json[0]
    assert query_match == serialize(seed_list[0])


def test_all_events_within_max_radius(client, seed_list):
    point = to_shape(seed_list[0].geo)
    lon = point.x
    lat = point.y
    radius_m = 5000
    res = client.get(f"/api/v1/events?lon={lon}&lat={lat}&radius_m={radius_m}")
    assert res.status_code == 200
    assert isinstance(res.json, list)
    assert len(res.json) == len(seed_list)

    query_list = res.json
    sorted_list = sorted(seed_list, key=lambda e: e.starts_at)
    for i, event in enumerate(sorted_list):
        assert query_list[i] == serialize(event)
