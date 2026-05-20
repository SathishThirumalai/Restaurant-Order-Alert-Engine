"""
Integration tests for the Restaurant Order Manager - Week 1

Run with: pytest tests.py -v
"""

import pytest
from fastapi.testclient import TestClient
from main import app


@pytest.fixture
def client():
    """Create test client"""
    with TestClient(app) as client:
        yield client


class TestOrders:
    """Order CRUD tests - Week 1 Core Testing"""
    
    def test_home_endpoint(self, client):
        """Test home endpoint"""
        response = client.get("/")
        assert response.status_code == 200
        assert "Restaurant Order" in response.json()["message"]
    
    def test_health_check(self, client):
        """Test health check"""
        response = client.get("/health")
        assert response.status_code == 200
        assert response.json()["status"] == "healthy"
    
    def test_create_order(self, client):
        """Test creating a new order - FORM VALIDATION"""
        response = client.post("/api/orders", json={
            "customer_name": "John Doe",
            "status": "PLACED"
        })
        assert response.status_code == 200
        data = response.json()
        assert data["customer_name"] == "John Doe"
        assert data["status"] == "PLACED"
    
    def test_create_order_missing_name(self, client):
        """Test form validation - missing required field"""
        response = client.post("/api/orders", json={
            "status": "PLACED"
        })
        assert response.status_code == 422  # Validation error
    
    def test_get_all_orders(self, client):
        """Test retrieving all orders - API FLOW"""
        # Create an order first
        client.post("/api/orders", json={
            "customer_name": "Test Customer",
            "status": "PLACED"
        })
        
        # Get all orders
        response = client.get("/api/orders")
        assert response.status_code == 200
        orders = response.json()
        assert isinstance(orders, list)
        assert len(orders) > 0
    
    def test_get_order_by_id(self, client):
        """Test getting specific order by ID - CRUD"""
        # Create an order
        create_resp = client.post("/api/orders", json={
            "customer_name": "Test Customer",
            "status": "PLACED"
        })
        order_id = create_resp.json()["id"]
        
        # Get it
        response = client.get(f"/api/orders/{order_id}")
        assert response.status_code == 200
        assert response.json()["id"] == order_id
        assert response.json()["customer_name"] == "Test Customer"
    
    def test_get_nonexistent_order(self, client):
        """Test error handling - 404 not found"""
        response = client.get("/api/orders/999999")
        assert response.status_code == 404
    
    def test_update_order_status(self, client):
        """Test updating order status - DATABASE INSERT"""
        # Create order
        create_resp = client.post("/api/orders", json={
            "customer_name": "Test Customer",
            "status": "PLACED"
        })
        order_id = create_resp.json()["id"]
        
        # Update status
        response = client.put(f"/api/orders/{order_id}", json={
            "status": "READY"
        })
        assert response.status_code == 200
        assert response.json()["status"] == "READY"
    
    def test_delete_order(self, client):
        """Test deleting order - CRUD"""
        # Create order
        create_resp = client.post("/api/orders", json={
            "customer_name": "Test Customer",
            "status": "PLACED"
        })
        order_id = create_resp.json()["id"]
        
        # Delete it as admin
        response = client.delete(f"/api/orders/{order_id}", headers={"x-role": "admin"})
        assert response.status_code == 200
        
        # Verify it's gone
        get_resp = client.get(f"/api/orders/{order_id}")
        assert get_resp.status_code == 404
    
    def test_get_orders_by_status(self, client):
        """Test filtering orders by status"""
        # Create orders with different statuses
        client.post("/api/orders", json={
            "customer_name": "Order1",
            "status": "PLACED"
        })
        client.post("/api/orders", json={
            "customer_name": "Order2",
            "status": "READY"
        })
        client.post("/api/orders", json={
            "customer_name": "Order3",
            "status": "READY"
        })
        
        # Get only READY orders
        response = client.get("/api/orders/status/READY")
        assert response.status_code == 200
        ready_orders = response.json()
        assert len(ready_orders) >= 2
        assert all(o["status"] == "READY" for o in ready_orders)


if __name__ == "__main__":
    print("Run tests with: pytest tests.py -v")
