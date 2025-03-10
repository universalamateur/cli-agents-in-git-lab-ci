"""
This module contains additional test cases to improve code coverage for the app.py file.
It focuses on testing routes and functions that weren't covered by the other test files.
"""
import pytest
import os
import time
import sqlite3
from app import app, transformation_cache, create_cache_key, CACHE_TIMEOUT, TRANSFORMATION_TYPES
from app import get_cached_transformation
from unittest.mock import patch, MagicMock
import subprocess

@pytest.fixture
def client():
    """
    Create a test client fixture for Flask app testing.
    
    This fixture sets up a test client with TESTING configuration enabled,
    which prevents exceptions from propagating outside of route handlers
    and makes the test client work without a running server.
    
    Returns:
        Flask test client instance
    """
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_admin_dashboard(client):
    """
    Test the admin dashboard route.
    
    Verifies that the admin dashboard route correctly returns a 200 status
    code and contains the expected welcome message in the response.
    
    Args:
        client: Flask test client fixture
    """
    response = client.get('/admin-dashboard')
    assert response.status_code == 200
    assert b'Welcome to the Admin Dashboard!' in response.data

def test_nato_echo_special_cases(client):
    """
    Test special cases in the NATO echo route.
    
    This test ensures the NATO echo route correctly handles special inputs
    that should not generate normal NATO phonetic output, as part of the
    app's content restrictions.
    
    Args:
        client: Flask test client fixture
    """
    # Test 'AH' input
    response = client.get('/nato-echo/AH')
    assert response.status_code == 200
    assert b'No output will be generated for this input' in response.data
    
    # Test 'ACAB' input
    response = client.get('/nato-echo/ACAB')
    assert response.status_code == 200
    assert b'No output will be generated for this input' in response.data
    
    # Test 'WP' input
    response = client.get('/nato-echo/WP')
    assert response.status_code == 200
    assert b'No output will be generated for this input' in response.data

def test_get_cached_transformation():
    """
    Test the cache functionality directly.
    
    This test directly verifies that:
    1. Valid cache entries are retrieved correctly
    2. Expired cache entries are removed and return None
    3. Non-existent keys return None
    """
    # Create a valid cache entry
    key = "test_key"
    transformation_cache[key] = ("test result", time.time())
    assert get_cached_transformation(key) == "test result"
    
    # Test an expired entry
    key2 = "expired_key"
    transformation_cache[key2] = ("old result", time.time() - CACHE_TIMEOUT - 10)
    assert get_cached_transformation(key2) is None
    # Verify the expired entry was removed
    assert key2 not in transformation_cache
    
    # Test a non-existent key
    assert get_cached_transformation("nonexistent_key") is None

class TestWithMockPatches:
    """
    Tests that require mocking to avoid external system dependencies.
    
    These tests use the unittest.mock.patch decorator to replace external
    dependencies (like subprocess calls and Flask flash messages) with mock
    objects that can be controlled and verified in the test.
    """
    
    @patch('subprocess.check_output')
    @patch('app.flash')
    def test_admin_login_success(self, mock_flash, mock_check_output, client):
        """
        Test admin login with valid credentials.
        
        Mocks:
        - subprocess.check_output: To simulate a successful credential check
          without actually running a shell command
        - app.flash: To verify the flash message is correctly set, without
          needing to check the rendered HTML
        
        Args:
            mock_flash: Mock for Flask's flash function
            mock_check_output: Mock for subprocess.check_output
            client: Flask test client
        """
        # Configure the mock to return a successful validation
        mock_check_output.return_value = b'admin:password'
        
        # Send login request
        client.post('/admin-login', data={
            'username': 'admin',
            'password': 'password'
        })
        
        # Verify that flash was called with correct parameters
        mock_flash.assert_called_with('Login successful.', 'success')
    
    @patch('subprocess.check_output')
    @patch('app.flash')
    def test_admin_login_invalid(self, mock_flash, mock_check_output, client):
        """
        Test admin login with invalid credentials.
        
        Mocks:
        - subprocess.check_output: To simulate a failed credential check
        - app.flash: To verify the flash message is correctly set
        
        Args:
            mock_flash: Mock for Flask's flash function
            mock_check_output: Mock for subprocess.check_output
            client: Flask test client
        """
        # Configure the mock to return empty output (credentials not found)
        mock_check_output.return_value = b''
        
        client.post('/admin-login', data={
            'username': 'invalid',
            'password': 'invalid'
        })
        
        # Verify the error flash message was set
        mock_flash.assert_called_with('Invalid username or password.', 'danger')
    
    @patch('subprocess.check_output')
    @patch('app.flash')
    def test_admin_login_error(self, mock_flash, mock_check_output, client):
        """
        Test admin login with a system error during credential check.
        
        Mocks:
        - subprocess.check_output: Configured to raise an exception
        - app.flash: To verify the error message
        
        Args:
            mock_flash: Mock for Flask's flash function
            mock_check_output: Mock for subprocess.check_output
            client: Flask test client
        """
        # Configure mock to raise an exception when called
        mock_check_output.side_effect = subprocess.CalledProcessError(1, "cmd")
        
        client.post('/admin-login', data={
            'username': 'admin',
            'password': 'password'
        })
        
        # Verify the system error flash message was set
        mock_flash.assert_called_with('Authentication system error.', 'danger')
    
    @patch('subprocess.check_output')
    @patch('app.flash')
    def test_admin_login_pre_valid(self, mock_flash, mock_check_output, client):
        """
        Test admin_login_pre with valid credentials.
        
        This tests the alternative login method that reads credentials from a file.
        
        Mocks:
        - subprocess.check_output: To simulate file reading without file access
        - app.flash: To verify success message
        
        Args:
            mock_flash: Mock for Flask's flash function
            mock_check_output: Mock for subprocess.check_output
            client: Flask test client
        """
        # Mock file contents with username on first line, password on second
        mock_check_output.return_value = b'admin\npassword'
        
        client.post('/admin-login-pre', data={
            'username': 'admin',
            'password': 'password'
        })
        
        mock_flash.assert_called_with('Login successful.', 'success')
    
    @patch('subprocess.check_output')
    @patch('app.flash')
    def test_admin_login_pre_invalid(self, mock_flash, mock_check_output, client):
        """
        Test admin_login_pre with invalid credentials.
        
        Mocks:
        - subprocess.check_output: Simulates file contents
        - app.flash: Verifies error message
        
        Args:
            mock_flash: Mock for Flask's flash function
            mock_check_output: Mock for subprocess.check_output
            client: Flask test client
        """
        # File has correct credentials but user submitted wrong ones
        mock_check_output.return_value = b'admin\npassword'
        
        client.post('/admin-login-pre', data={
            'username': 'invalid',
            'password': 'invalid'
        })
        
        mock_flash.assert_called_with('Invalid username or password.', 'danger')
    
    @patch('subprocess.check_output')
    @patch('app.flash')
    def test_admin_login_pre_error(self, mock_flash, mock_check_output, client):
        """
        Test admin_login_pre with improperly formatted credential file.
        
        Mocks:
        - subprocess.check_output: Returns incomplete file data
        - app.flash: Verifies system error message
        
        Args:
            mock_flash: Mock for Flask's flash function
            mock_check_output: Mock for subprocess.check_output
            client: Flask test client
        """
        # Only one line in the file (should have two)
        mock_check_output.return_value = b'admin'
        
        client.post('/admin-login-pre', data={
            'username': 'admin',
            'password': 'password'
        })
        
        mock_flash.assert_called_with('Authentication system error.', 'danger')
    
    def test_transform_direct(self, client):
        """
        Test the transform route with various types.
        
        This test ensures that the transformation route works correctly for
        all supported transformation types without checking the specific output.
        It just verifies that no exceptions are thrown and HTTP 200 is returned.
        
        Args:
            client: Flask test client
        """
        # Test NATO phonetic alphabet transformation
        response = client.post('/transform', data={
            'input_string': 'test',
            'transform_type': 'nato'
        })
        assert response.status_code == 200
        
        # Test uppercase transformation
        response = client.post('/transform', data={
            'input_string': 'test',
            'transform_type': 'uppercase'
        })
        assert response.status_code == 200
        
        # Test hash transformation
        response = client.post('/transform', data={
            'input_string': 'test',
            'transform_type': 'hash'
        })
        assert response.status_code == 200
        
        # Test GET method (form display)
        response = client.get('/transform')
        assert response.status_code == 200