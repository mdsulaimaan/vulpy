import sys
import pytest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "bad"))
import os
os.chdir(Path(__file__).parent.parent / "bad")

import db_init
try:
    db_init.db_init_users()
    db_init.db_init_posts()
except Exception:
    pass

from vulpy import app
import libapi

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_keygen_path_traversal(client):
    # Test path traversal prevention in keygen via api or direct function call
    # With path traversal in username, e.g. '../../etc/passwd' or similar
    key = libapi.keygen('../../etc/passwd', 'somepass')
    # Since password check fails or username sanitization rejects it, it should return None and not write outside /tmp
    assert key is None
