import pytest
# from fastapi.testclient import TestClient # Removed type hint import

def test_read_main(client):
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Welcome to Cab Management System"}

def test_create_user_role(client):
    response = client.post("/roles/", json={"name": "Driver", "permissions": ["drive", "view_rides"]})
    assert response.status_code == 200
    assert response.json() == {"name": "Driver", "permissions": ["drive", "view_rides"], "id": 1}

def test_get_user_roles(client):
    response = client.get("/roles/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)
    if response.json():
        assert "permissions" in response.json()[0]
        assert isinstance(response.json()[0]["permissions"], list)

def test_create_booking(client):
    response = client.post("/bookings/", json={
        "passenger_id": 1,
        "pickup_location": "Central Station",
        "dropoff_location": "LHR Airport T5",
        "vehicle_class": "Premium Sedan"
    })
    assert response.status_code == 200
    assert response.json() == {
        "passenger_id": 1,
        "pickup_location": "Central Station",
        "dropoff_location": "LHR Airport T5",
        "vehicle_class": "Premium Sedan",
        "id": 1,
        "status": "pending",
        "driver_id": None
    }

def test_assign_driver_to_booking(client):
    # First create a booking
    client.post("/bookings/", json={
        "passenger_id": 1,
        "pickup_location": "Central Station",
        "dropoff_location": "LHR Airport T5",
        "vehicle_class": "Premium Sedan"
    })
    # Then assign a driver
    response = client.put("/bookings/1/assign", json={"driver_id": 1})
    assert response.status_code == 200
    assert response.json()["status"] == "assigned"
    assert response.json()["driver_id"] == 1

def test_get_live_tracking_data(client):
    response = client.get("/tracking/live")
    assert response.status_code == 200
    assert isinstance(response.json(), list)
    assert all(key in response.json()[0] for key in ["driver_id", "latitude", "longitude", "status"])

def test_process_payment(client):
    # Create a booking first for the payment to reference
    client.post("/bookings/", json={
        "passenger_id": 1,
        "pickup_location": "Central Station",
        "dropoff_location": "LHR Airport T5",
        "vehicle_class": "Premium Sedan"
    })
    response = client.post("/payments/process", json={
        "booking_id": 1,
        "amount": 42.50,
        "payment_method": "credit_card"
    })
    assert response.status_code == 200
    assert response.json() == {"booking_id": 1, "amount": 42.50, "payment_method": "credit_card", "status": "completed", "id": 1}

def test_get_reports(client):
    response = client.get("/reports/daily")
    assert response.status_code == 200
    assert isinstance(response.json(), dict)
    assert "total_rides" in response.json()
    assert "total_revenue" in response.json()
