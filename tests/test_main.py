import pytest
from fastapi.testclient import TestClient
from main import app
import os
import json

client = TestClient(app)

# Test data
test_user = {
    "email": "test@example.com",
    "password": "testpassword123"
}

def setup_module():
    """Setup test environment"""
    # Clean up any existing test data
    if os.path.exists("users.json"):
        os.remove("users.json")

def teardown_module():
    """Clean up after tests"""
    if os.path.exists("users.json"):
        os.remove("users.json")

def test_root_endpoint():
    """Test root endpoint"""
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "FastAPI Authentication Server"}

def test_register_user():
    """Test user registration"""
    response = client.post("/register", json=test_user)
    assert response.status_code == 200
    assert response.json()["email"] == test_user["email"]

def test_register_duplicate_user():
    """Test duplicate user registration"""
    # First registration
    client.post("/register", json=test_user)
    
    # Attempt duplicate registration
    response = client.post("/register", json=test_user)
    assert response.status_code == 400
    assert "Email already registered" in response.json()["detail"]

def test_login_success():
    """Test successful login"""
    # Register user first
    client.post("/register", json=test_user)
    
    # Login
    response = client.post("/login", json=test_user)
    assert response.status_code == 200
    assert "access_token" in response.json()
    assert response.json()["token_type"] == "bearer"

def test_login_invalid_credentials():
    """Test login with invalid credentials"""
    invalid_user = {
        "email": "nonexistent@example.com",
        "password": "wrongpassword"
    }
    
    response = client.post("/login", json=invalid_user)
    assert response.status_code == 401
    assert "Incorrect email or password" in response.json()["detail"]

def test_protected_endpoint_without_token():
    """Test accessing protected endpoint without token"""
    response = client.get("/me")
    assert response.status_code == 403

def test_protected_endpoint_with_token():
    """Test accessing protected endpoint with valid token"""
    # Register and login
    client.post("/register", json=test_user)
    login_response = client.post("/login", json=test_user)
    token = login_response.json()["access_token"]
    
    # Access protected endpoint
    headers = {"Authorization": f"Bearer {token}"}
    response = client.get("/me", headers=headers)
    assert response.status_code == 200
    assert response.json()["email"] == test_user["email"]

def test_protected_endpoint_with_invalid_token():
    """Test accessing protected endpoint with invalid token"""
    headers = {"Authorization": "Bearer invalid_token"}
    response = client.get("/me", headers=headers)
    assert response.status_code == 401
