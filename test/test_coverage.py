"""
This module contains additional test cases to improve code coverage for the app.py file.
It focuses on testing routes and functions that weren't covered by the other test files.
"""
import pytest
import os
import time
import sqlite3
from app import app, TRANSFORMATION_TYPES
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

def test_cached_transformations_route(client):
    """
    Test the cached transformations display route.
    
    This test verifies that the new session-based caching works correctly
    by checking that transformations are stored in the session.
    """
    with client.session_transaction() as sess:
        sess['transformations'] = {'hello_nato': 'Hotel Echo Lima Lima Oscar'}
    
    response = client.get('/cached-transformations')
    assert response.status_code == 200
    assert b'Hotel Echo Lima Lima Oscar' in response.data

class TestWithMockPatches:
    """
    Tests that require mocking to avoid external system dependencies.
    
    These tests use the unittest.mock.patch decorator to replace external
    dependencies (like subprocess calls and Flask flash messages) with mock
    objects that can be controlled and verified in the test.
    """
    
    @patch('os.path.exists')
    @patch('builtins.open', new_callable=MagicMock)
    @patch('app.flash')
    def test_admin_login_success(self, mock_flash, mock_open, mock_exists, client):
        """
        Test admin login with valid credentials using secure method.
        
        Mocks:
        - os.path.exists: To simulate file existence
        - builtins.open: To simulate file reading
        - app.flash: To verify the flash message is correctly set
        
        Args:
            mock_flash: Mock for Flask's flash function
            mock_open: Mock for file open operation
            mock_exists: Mock for os.path.exists
            client: Flask test client
        """
        # Configure mocks for secure authentication
        mock_exists.return_value = True
        mock_file = MagicMock()
        mock_file.__enter__.return_value = mock_file
        mock_file.__iter__.return_value = iter(['admin:password\n'])
        mock_open.return_value = mock_file
        
        # Send login request
        response = client.post('/admin-login', data={
            'username': 'admin',
            'password': 'password'
        })
        
        # Verify that flash was called with correct parameters
        mock_flash.assert_called_with('Login successful.', 'success')
    
    @patch('os.path.exists')
    @patch('builtins.open', new_callable=MagicMock)
    @patch('app.flash')
    def test_admin_login_invalid(self, mock_flash, mock_open, mock_exists, client):
        """
        Test admin login with invalid credentials.
        
        Args:
            mock_flash: Mock for Flask's flash function
            mock_open: Mock for file open operation
            mock_exists: Mock for os.path.exists
            client: Flask test client
        """
        # Configure mocks for no matching credentials
        mock_exists.return_value = True
        mock_file = MagicMock()
        mock_file.__enter__.return_value = mock_file
        mock_file.__iter__.return_value = iter(['admin:password\n'])
        mock_open.return_value = mock_file
        
        client.post('/admin-login', data={
            'username': 'invalid',
            'password': 'invalid'
        })
        
        # Verify the error flash message was set
        mock_flash.assert_called_with('Invalid username or password.', 'danger')
    
    @patch('subprocess.check_output')
    @patch('app.flash')
    def test_admin_login_vulnerable_mode(self, mock_flash, mock_check_output, client):
        """
        Test admin login with vulnerable mode enabled.
        
        Args:
            mock_flash: Mock for Flask's flash function
            mock_check_output: Mock for subprocess.check_output
            client: Flask test client
        """
        # Configure mock for vulnerable method
        mock_check_output.return_value = b'admin:password'
        
        response = client.post('/admin-login?vulnerable=true', data={
            'username': 'admin',
            'password': 'password'
        })
        
        # Verify the success flash message was set
        mock_flash.assert_called_with('Login successful.', 'success')
    
    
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