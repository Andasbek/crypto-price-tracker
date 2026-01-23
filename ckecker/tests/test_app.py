
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from unittest.mock import patch, MagicMock
from app import get_binance_price, save_price


def test_get_binance_price_success():
    with patch('requests.get') as mock_get:
        mock_response = MagicMock()
        mock_response.json.return_value = {'price': '50000.00'}
        mock_response.status_code = 200
        mock_get.return_value = mock_response

        price = get_binance_price()
        assert price == '50000.00'

def test_get_binance_price_failure():
    with patch('requests.get') as mock_get:
        mock_get.side_effect = Exception("API Error")

        price = get_binance_price()
        assert price is None

def test_save_price():
    with patch('app.collection') as mock_collection:
        save_price('50000.00')
        mock_collection.insert_one.assert_called_once()
        args, _ = mock_collection.insert_one.call_args
        assert args[0]['price'] == '50000.00'
        assert args[0]['symbol'] == 'BTCUSDT'
