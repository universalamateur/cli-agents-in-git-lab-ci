"""
This module tests the transformation functionality of the application.

It focuses on:
1. Testing each transformation type (NATO phonetic, uppercase, hash)
2. Testing the input validation function
3. Testing the caching mechanism
"""
import pytest
from app import app, validate_input, get_cached_transformation, create_cache_key, transformation_cache
from hashlib import sha256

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

def test_transform_page_load(client):
    """
    Test that the transform page loads correctly.
    
    Verifies that:
    1. The page returns a 200 status code
    2. The page title is displayed
    3. The input form prompt is displayed
    
    Args:
        client: Flask test client
    """
    response = client.get('/transform')
    assert response.status_code == 200
    assert b'String Transformer' in response.data
    assert b'Enter your text' in response.data

def test_nato_transformation(client):
    """
    Test NATO phonetic alphabet transformation.
    
    Sends a POST request to the transform endpoint with the 'nato' transformation
    type and verifies the correct NATO phonetic representation is returned.
    
    Args:
        client: Flask test client
    """
    response = client.post('/transform', data={
        'input_string': 'Hello',
        'transform_type': 'nato'
    })
    assert response.status_code == 200
    assert b'Hotel Echo Lima Lima Oscar' in response.data

def test_uppercase_transformation(client):
    """
    Test uppercase with underscore transformation.
    
    Sends a POST request to the transform endpoint with the 'uppercase' transformation
    type and verifies the string is converted to uppercase with spaces replaced by
    underscores.
    
    Args:
        client: Flask test client
    """
    response = client.post('/transform', data={
        'input_string': 'hello world',
        'transform_type': 'uppercase'
    })
    assert response.status_code == 200
    assert b'HELLO_WORLD' in response.data

def test_hash_transformation(client):
    """
    Test SHA-256 hash transformation.
    
    Manually calculates the expected SHA-256 hash and compares it with
    the result returned by the application.
    
    Args:
        client: Flask test client
    """
    test_string = 'hello'
    # Independently calculate the expected hash
    expected_hash = sha256(test_string.encode('utf-8')).hexdigest()
    
    # Send the request to the application
    response = client.post('/transform', data={
        'input_string': test_string,
        'transform_type': 'hash'
    })
    
    # Verify the result
    assert response.status_code == 200
    assert expected_hash.encode() in response.data

def test_validate_input_function():
    """
    Test the input validation function directly.
    
    This tests all branches of the validate_input function:
    1. Valid input returns True
    2. Empty input returns False
    3. Too long input returns False
    4. Input with invalid characters returns False
    
    The function is tested directly without going through the Flask route.
    """
    # Valid input - only letters and spaces
    assert validate_input("Hello World")[0] is True
    
    # Empty input
    assert validate_input("")[0] is False
    
    # Too long input (over 1000 characters)
    assert validate_input("a" * 1001)[0] is False
    
    # Input with invalid characters (symbols)
    assert validate_input("Hello@World!")[0] is False

def test_caching_mechanism():
    """
    Test the transformation caching mechanism.
    
    This test verifies that:
    1. Initially, a cache key returns None (not cached)
    2. After performing a transformation, the result is cached
    3. The cached result can be retrieved with the same key
    
    The test uses a unique input string to avoid conflicts with other tests
    that might modify the global cache.
    """
    # Create a unique key to avoid conflicts with other tests
    # Use a unique string that won't be used elsewhere
    unique_str = "unique_test_string_qwerty12345"
    key = create_cache_key(unique_str, "nato")
    
    # Clear any existing cache entry to ensure test isolation
    if key in transformation_cache:
        del transformation_cache[key]
    
    # Step 1: Initially should return None (not cached)
    assert get_cached_transformation(key) is None
    
    # Step 2: Perform a transformation which should cache the result
    client = app.test_client()
    client.post('/transform', data={
        'input_string': unique_str,
        'transform_type': 'nato'
    })
    
    # Step 3: Verify the result is now cached
    cached_result = get_cached_transformation(key)
    assert cached_result is not None

