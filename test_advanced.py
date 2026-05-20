import pytest
from fastapi.testclient import TestClient
from main import app
from database import get_db, SessionLocal
from models import Order
from datetime import datetime, timedelta

@pytest.fixture
def client():
    with TestClient(app) as client:
        yield client

@pytest.fixture
def db_session():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

class TestAdvancedFeatures:
    def test_smart_alert_engine(self, client, db_session):
        # Create an order
        response = client.post("/api/orders", json={"customer_name": "Alert Test", "status": "PREPARING"})
        order_id = response.json()["id"]
        
        # Modify the updated_at in DB to be 11 mins ago
        order = db_session.query(Order).filter(Order.id == order_id).first()
        order.updated_at = datetime.utcnow() - timedelta(minutes=11)
        db_session.commit()
        
        # Trigger get_orders to activate smart alert
        client.get("/api/orders")
        
        # Verify it became DELAYED
        order = db_session.query(Order).filter(Order.id == order_id).first()
        assert order.status == "DELAYED"

    def test_invalid_status_validation(self, client):
        # Invalid status on creation
        response = client.post("/api/orders", json={"customer_name": "Invalid Status", "status": "COOKING"})
        assert response.status_code == 422
        
        # Valid status with DELIVERED
        response = client.post("/api/orders", json={"customer_name": "Delivery Test", "status": "DELIVERED"})
        assert response.status_code == 200

    def test_delete_role_restriction(self, client):
        res = client.post("/api/orders", json={"customer_name": "Role Test", "status": "PLACED"})
        order_id = res.json()["id"]
        
        # Try deleting as staff
        del_staff = client.delete(f"/api/orders/{order_id}", headers={"x-role": "staff"})
        assert del_staff.status_code == 403
        
        # Try deleting as admin
        del_admin = client.delete(f"/api/orders/{order_id}", headers={"x-role": "admin"})
        assert del_admin.status_code == 200

    def test_export_role_restriction(self, client):
        # Try export as staff
        export_staff = client.get("/api/export", headers={"x-role": "staff"})
        assert export_staff.status_code == 403
        
        # Try export as admin
        export_admin = client.get("/api/export", headers={"x-role": "admin"})
        assert export_admin.status_code == 200
        assert export_admin.headers["content-type"] == "text/csv; charset=utf-8"

    def test_search_orders(self, client):
        # Create an order with unique name
        unique_name = "ZebraSearchTest"
        client.post("/api/orders", json={"customer_name": unique_name, "status": "PLACED"})
        
        # Search by name
        res = client.get(f"/api/orders/search/{unique_name}")
        assert res.status_code == 200
        assert len(res.json()) >= 1
        assert res.json()[0]["customer_name"] == unique_name

    def test_analytics(self, client):
        res = client.get("/api/analytics")
        assert res.status_code == 200
        data = res.json()
        assert "total" in data
        assert "counts" in data
        assert "PLACED" in data["counts"]
        assert "DELIVERED" in data["counts"]
