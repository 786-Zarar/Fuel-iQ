from fastapi.testclient import TestClient

from backend.app.main import app

client = TestClient(app)


def test_trip_crud():
    trip_id = "AUTO_TEST_001"

    # Clean up any previous test record
    client.delete(f"/trips/{trip_id}")

    # CREATE
    create_response = client.post(
        "/trips/",
        json={
            "trip_id": trip_id,
            "truck_id": "TRUCK001",
            "truck_type": "Heavy",
            "planned_distance_km": 250,
            "fuel_consumed_liters": 65,
        },
    )
    assert create_response.status_code == 201

    # READ ALL
    response = client.get("/trips/")
    assert response.status_code == 200
    assert any(t["trip_id"] == trip_id for t in response.json())

    # READ ONE
    response = client.get(f"/trips/{trip_id}")
    assert response.status_code == 200
    assert response.json()["trip_id"] == trip_id

    # UPDATE
    response = client.put(
        f"/trips/{trip_id}",
        json={
            "trip_id": trip_id,
            "truck_id": "TRUCK001",
            "truck_type": "Heavy",
            "planned_distance_km": 300,
            "fuel_consumed_liters": 70,
        },
    )
    assert response.status_code == 200
    assert response.json()["planned_distance_km"] == 300

    # DELETE
    response = client.delete(f"/trips/{trip_id}")
    assert response.status_code == 200

    # VERIFY DELETION
    response = client.get(f"/trips/{trip_id}")
    assert response.status_code == 404
