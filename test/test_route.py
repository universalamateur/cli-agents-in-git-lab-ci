import pytest
from app import app

@pytest.fixture
def client():
    with app.test_client() as client:
        yield client

def test_home_route(client):
    """Test the home route"""
    response = client.get('/')
    assert response.status_code == 200
    assert b'Home Page' in response.data

def test_home_route_template(client, mocker):
    """Test that the home route uses the correct template and title"""
    mock_render = mocker.patch('app.render_template')
    client.get('/')
    mock_render.assert_called_once_with('home.html', title='Home Page')

def test_home_route_method(client):
    """Test that the home route only responds to GET requests"""
    response = client.post('/')
    assert response.status_code == 405  # Method Not Allowed

def test_home_page(client):
    rv = client.get('/')
    assert rv.status_code == 200
    assert b'Home Page' in rv.data

def test_about_page(client):
    rv = client.get('/about')
    assert rv.status_code == 200
    assert b'About Us' in rv.data

def test_contact_page(client):
    rv = client.get('/contact')
    assert rv.status_code == 200
    assert b'Contact Us' in rv.data

def test_hello_world(client):
    rv = client.get('/hello-world')
    assert rv.status_code == 200
    assert b'Hello World!' in rv.data

def test_admin_login_page(client):
    rv = client.get('/admin-login')
    assert rv.status_code == 200
    assert b'Admin Login' in rv.data

def test_admin_dashboard_redirect(client):
    rv = client.post('/admin-login', data=dict(username='admin', password='password'), follow_redirects=True)
    assert b'Welcome to the Admin Dashboard!' not in rv.data   #Assuming credentials are not in secret.txt

def test_submit_contact_form(client):
    rv = client.post('/submit-contact-form', data=dict(name='Test User', email='test@example.com', message='Hello'), follow_redirects=True)
    assert rv.status_code == 200
    assert b'Thank you Test User' in rv.data

def test_echo_alphabet(client): 
    rv = client.get('/echo-alphabet/hello') 
    assert rv.status_code == 200 
    assert rv.data == b'HELLO'

def test_single_letter(client):
    response = client.get('/nato-echo/A')
    assert response.data.decode() == 'Alpha'

def test_multiple_letters(client):
    response = client.get('/nato-echo/HELLO')
    assert response.data.decode() == 'Hotel Echo Lima Lima Oscar'

def test_mixed_case(client):
    response = client.get('/nato-echo/HeLLo')
    assert response.data.decode() == 'Hotel Echo Lima Lima Oscar'

def test_numbers_and_symbols(client):
    response = client.get('/nato-echo/H3LL0!')
    assert response.data.decode() == 'Hotel 3 Lima Lima 0 !'

# def test_spaces(client):
#     response = client.get('/nato-echo/SOS%20HELP')
#     assert response.data.decode() == 'Sierra Oscar Sierra Hotel Echo Lima Papa'

def test_empty_string(client):
    response = client.get('/nato-echo/')
    assert response.status_code == 400
    assert response.data.decode() == "Error: Input string is empty"

def test_specific_input_hh(client):
    response = client.get('/nato-echo/HH')
    assert response.data.decode() == 'No output will be generated for this input.'

# def test_specific_input_ah(client):
#     response = client.get('/nato-echo/AH')
#     assert response.data.decode() == 'No output will be generated for this input.'

# def test_url_encoding(client):
#     response = client.get('/nato-echo/Hello%20World%21')
#     assert response.data.decode() == 'Hotel Echo Lima Lima Oscar Whiskey Oscar Romeo Lima Delta !'

# Commented out as it includes a db
# def test_check_username_present(client, monkeypatch):
#     def mock_open(*args, **kwargs):
#         from io import StringIO
#         return StringIO('testuser\nanotheruser')

#     monkeypatch.setattr('builtins.open', mock_open)
#     rv = client.post('/check-username', data=dict(username='testuser'), follow_redirects=True)
#     assert b"Username 'testuser' is present in user.txt" in rv.data

# def test_check_username_not_present(client, monkeypatch):
#     def mock_open(*args, **kwargs):
#         from io import StringIO
#         return StringIO('testuser\nanotheruser')

#     monkeypatch.setattr('builtins.open', mock_open)
#     rv = client.post('/check-username', data=dict(username='missinguser'), follow_redirects=True)
#     assert b"Username 'missinguser' is not present in user.txt" in rv.data

# def test_check_username_file_not_found(client, monkeypatch):
#     def mock_open(*args, **kwargs):
#         raise FileNotFoundError

#     monkeypatch.setattr('builtins.open', mock_open)
#     rv = client.post('/check-username', data=dict(username='testuser'), follow_redirects=True)
#     assert b"File 'user.txt' not found" in rv.data

# Testing the file routes, commented out for still mocking todo
# def test_get_file_path_traversal(client):
#     rv = client.get('/get-file/../../../etc/passwd') 
#     assert rv.status_code == 200 
#     assert b'root:' in rv.data

# def test_submit_contact_form_xss(client):
#     xss_payload = "<script>alert('XSS')</script>" 
#     rv = client.post('/submit-contact-form', data={ 'name': 'Test User', 'email': 'test@example.com', 'message': xss_payload })
#     assert rv.status_code == 200 
#     assert xss_payload.encode() in rv.data