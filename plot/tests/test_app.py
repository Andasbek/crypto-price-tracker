
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pytest
from app import app
from unittest.mock import patch, MagicMock

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_index_route(client):
    response = client.get('/')
    assert response.status_code == 200

def test_data_route(client):
    with patch('app.collection') as mock_collection:
        # Mocking MongoDB cursor
        mock_cursor = MagicMock()
        mock_cursor.sort.return_value = mock_cursor
        mock_cursor.limit.return_value = [
            {"timestamp": "2024-01-01T00:00:00", "price": "100"},
            {"timestamp": "2024-01-01T00:00:05", "price": "101"}
        ]
        mock_collection.find.return_value = mock_cursor

        response = client.get('/data')
        assert response.status_code == 200
        data = response.json
        assert len(data) == 2
        assert data[0]['price'] == 100.0
