"""
This module tests file access related functionality in the application.

It focuses on:
1. Testing the file access route (get_file) which is vulnerable to path traversal
2. Testing the check_username function that uses database access (SQL injection vulnerability)

Both tests use mocking to avoid actual file system or database access during testing.
"""
import pytest
import os
from unittest.mock import patch, mock_open
from app import app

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

@patch('app.os.path.join')
@patch('app.send_file')
def test_get_file_route(mock_send_file, mock_join, client):
    """
    Test the get_file route which is vulnerable to path traversal.
    
    This test uses mocking to avoid actual file system access:
    
    Mocks:
    - os.path.join: To intercept the path construction
    - app.send_file: To prevent actual file access
    
    The test verifies that:
    1. os.path.join is called with the correct base directory and filename
    2. send_file is called with the joined path
    3. The response status code is 200
    
    Args:
        mock_send_file: Mock for Flask's send_file function
        mock_join: Mock for os.path.join function
        client: Flask test client
    """
    # Configure the mocks
    mock_join.return_value = '/app/files/test.txt'
    mock_send_file.return_value = 'File content'
    
    # Make the request
    response = client.get('/get-file/test.txt')
    
    # Verify the mocks were called correctly
    mock_join.assert_called_once_with('/app/files', 'test.txt')
    mock_send_file.assert_called_once_with('/app/files/test.txt')
    
    # Verify the response
    assert response.status_code == 200

@patch('sqlite3.connect')
def test_check_username_post(mock_connect, client):
    """
    Test the check_username route with POST method (SQL injection vulnerability).
    
    This test uses test_request_context to simulate a request without going through
    the full Flask routing mechanism, which would require templates to exist.
    
    Mocks:
    - sqlite3.connect: To prevent actual database access
    - flask.render_template: To avoid template rendering issues in tests
    
    The test verifies:
    1. When a username exists in the database, the correct success message is returned
    2. When a username doesn't exist, the correct "not found" message is returned
    
    Args:
        mock_connect: Mock for sqlite3.connect
        client: Flask test client
    """
    # Create a no-op render_template function to avoid template lookup
    with patch('flask.render_template', return_value=''):
        # Configure the mock database connection and cursor
        mock_cursor = mock_connect.return_value.cursor.return_value
        mock_cursor.fetchone.return_value = ('test_user',)  # User exists
        
        # Test with existing user
        # Using test_request_context to create request environment without routing
        with app.test_request_context('/check-username', method='POST', 
                                    data={'username': 'test_user'}):
            # Import and call the view function directly
            from app import check_username
            result = check_username()
            assert "test_user' is present in the database" in result
        
        # Test with non-existent user
        mock_cursor.fetchone.return_value = None  # User doesn't exist
        
        with app.test_request_context('/check-username', method='POST', 
                                    data={'username': 'non_existent'}):
            from app import check_username
            result = check_username()
            assert "non_existent' is not present in the database" in result