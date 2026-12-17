import os
import pytest
from pathlib import Path

import sqlite3
import sys
from pathlib import Path

# Ensure sys.path includes bad/
sys.path.insert(0, str(Path(__file__).parent.parent / "bad"))
import os
os.chdir(Path(__file__).parent.parent / "bad")

# Initialize DB if not present
import db_init
try:
    db_init.db_init_users()
    db_init.db_init_posts()
except sqlite3.OperationalError:
    pass

from vulpy import app

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_app_starts_and_login_page(client):
    res = client.get('/user/login')
    assert res.status_code == 200
    assert b'Login' in res.data or b'username' in res.data

def test_user_login_and_post_creation(client):
    # Login as admin
    res = client.post('/user/login', data={
        'username': 'admin',
        'password': 'SuperSecret'
    }, follow_redirects=True)
    assert res.status_code == 200

    # Create a post
    res = client.post('/posts/', data={
        'text': 'Hello from pytest smoke test!'
    }, follow_redirects=True)
    assert res.status_code == 200
    assert b'Hello from pytest smoke test!' in res.data
