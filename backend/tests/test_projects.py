def test_projects_crud(client):
    client.post('/api/auth/register', json={'email': 'b@example.com', 'password': 'password123'})
    r = client.post('/api/auth/login', json={'email': 'b@example.com', 'password': 'password123'})
    token = r.json()['access_token']

    r = client.post(
        '/api/projects',
        json={'name': 'My Project', 'description': 'desc', 'language': 'python'},
        headers={'Authorization': f'Bearer {token}'},
    )
    assert r.status_code == 200, r.text
    project_id = r.json()['id']

    r = client.get('/api/projects', headers={'Authorization': f'Bearer {token}'})
    assert r.status_code == 200
    assert any(p['id'] == project_id for p in r.json())

    r = client.delete(f'/api/projects/{project_id}', headers={'Authorization': f'Bearer {token}'})
    assert r.status_code == 200
