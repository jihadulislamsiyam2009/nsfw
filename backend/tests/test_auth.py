def test_register_login_me(client):
    r = client.post('/api/auth/register', json={'email': 'a@example.com', 'password': 'password123'})
    assert r.status_code == 200, r.text

    r = client.post('/api/auth/login', json={'email': 'a@example.com', 'password': 'password123'})
    assert r.status_code == 200, r.text
    tokens = r.json()
    assert 'access_token' in tokens

    r = client.get('/api/auth/me', headers={'Authorization': f"Bearer {tokens['access_token']}"})
    assert r.status_code == 200, r.text
    assert r.json()['email'] == 'a@example.com'
