import pytest
from app import app, validate_input, get_cached_transformation, create_cache_key
from hashlib import sha256

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_transform_page_load(client):
    """Test that the transform page loads correctly"""
    response = client.get('/transform')
    assert response.status_code == 200
    assert b'String Transformer' in response.data
    assert b'Enter your text' in response.data

def test_nato_transformation(client):
    """Test NATO phonetic alphabet transformation"""
    response = client.post('/transform', data={
        'input_string': 'Hello',
        'transform_type': 'nato'
    })
    assert response.status_code == 200
    assert b'Hotel Echo Lima Lima Oscar' in response.data

def test_uppercase_transformation(client):
    """Test uppercase with underscore transformation"""
    response = client.post('/transform', data={
        'input_string': 'hello world',
        'transform_type': 'uppercase'
    })
    assert response.status_code == 200
    assert b'HELLO_WORLD' in response.data

def test_hash_transformation(client):
    """Test SHA-256 hash transformation"""
    test_string = 'hello'
    expected_hash = sha256(test_string.encode('utf-8')).hexdigest()
    response = client.post('/transform', data={
        'input_string': test_string,
        'transform_type': 'hash'
    })
    assert response.status_code == 200
    assert expected_hash.encode() in response.data

def test_empty_input(client):
    """Test handling of empty input"""
    response = client.post('/transform', data={
        'input_string': '',
        'transform_type': 'nato'
    }, follow_redirects=True)
    assert b'Input string cannot be empty' in response.data

def test_too_long_input(client):
    """Test handling of input that exceeds maximum length"""
    long_string = 'a' * 1001
    response = client.post('/transform', data={
        'input_string': long_string,
        'transform_type': 'nato'
    }, follow_redirects=True)
    assert b'Input string too long' in response.data

def test_invalid_transform_type(client):
    """Test handling of invalid transformation type"""
    response = client.post('/transform', data={
        'input_string': 'hello',
        'transform_type': 'invalid'
    }, follow_redirects=True)
    assert b'Invalid transformation type selected' in response.data

def test_validate_input_function():
    """Test the input validation function"""
    # Valid input
    assert validate_input("Hello World")[0] is True
    # Empty input
    assert validate_input("")[0] is False
    # Too long input
    assert validate_input("a" * 1001)[0] is False
    # Input with invalid characters
    assert validate_input("Hello@World!")[0] is False

def test_caching_mechanism():
    """Test the caching mechanism"""
    # Create a cache key
    key = create_cache_key("test", "nato")
    # Initially should return None
    assert get_cached_transformation(key) is None
    
    # After transformation should be cached
    client = app.test_client()
    client.post('/transform', data={
        'input_string': 'test',
        'transform_type': 'nato'
    })
    
    # Now should return cached result
    cached_result = get_cached_transformation(key)
    assert cached_result is not None

